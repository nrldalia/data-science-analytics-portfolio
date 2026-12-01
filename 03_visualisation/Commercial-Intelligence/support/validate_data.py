"""Reconcile embedded source data and independently calculate scenario checks.

Run with Python 3 from any directory. Requires only the standard library.
"""
import base64
from collections import Counter, defaultdict
import csv
from datetime import date
from decimal import Decimal
import hashlib
import io
import json
import math
from pathlib import Path
import re
import zlib

from synthetic import BUDGET_COLUMNS, SALES_COLUMNS, csv_source, sources

PROJECT = Path(__file__).resolve().parents[1]
TABLES = PROJECT / "Commercial.SemanticModel" / "definition" / "tables"
MANIFEST = json.loads(Path(__file__).with_name("source-manifest.json").read_text())
D = Decimal

def snapshot(name, source_columns, source_rows):
    tmdl = (TABLES / f"{name}.tmdl").read_text()
    encoded = tmdl.split("Encoded = Text.Combine({", 1)[1].split("}),", 1)[0]
    payload = base64.b64decode("".join(re.findall(r'"([^"]+)"', encoded)), validate=True)
    raw = zlib.decompress(payload, wbits=-15)
    assert hashlib.sha256(raw).hexdigest() == MANIFEST[name]["source_sha256"]
    assert raw == csv_source(source_columns, source_rows)
    rows = list(csv.DictReader(io.StringIO(raw.decode())))
    assert len(rows) == MANIFEST[name]["rows"]
    return rows

def distinct(rows, *cols):
    keys = {tuple(row[col] for col in cols) for row in rows}
    assert len(keys) == len(rows), f"Duplicate values in {cols}"
    return keys

def load():
    geography, channels, products, budgets, sales = sources()
    return (
        snapshot("Geography", ["Market", "Region"], geography),
        snapshot("Channel", ["Channel", "Channel Group"], channels),
        snapshot("Product", ["SKU", "Product", "Category", "Import Origin", "Freight Exposed"],
                 [(*product[:-1], str(product[-1]).lower()) for product in products]),
        snapshot("Budget", BUDGET_COLUMNS, budgets),
        snapshot("Sales", SALES_COLUMNS, sales),
    )

def close(first, second):
    return math.isclose(first, second, abs_tol=.000001, rel_tol=1e-10)

def validate():
    geo, channels, products, budgets, sales = load()
    distinct(geo, "Market")
    distinct(channels, "Channel")
    distinct(products, "SKU")
    distinct(sales, "Line ID")
    distinct(budgets, "Month Start", "Market", "Channel")
    market_region = {row["Market"]: row["Region"] for row in geo}
    product_exposure = {row["SKU"]: row["Freight Exposed"] == "true" for row in products}
    channel_names = [row["Channel"] for row in channels]
    regions = list(dict.fromkeys(market_region.values()))
    assert Counter(market_region.values()) == {
        "Central": 3, "Northern": 4, "Southern": 3, "East Coast": 3, "East Malaysia": 3,
    }

    annual = defaultdict(Counter)
    channel_2025 = defaultdict(Counter)
    cells = defaultdict(Counter)
    orders = {}
    budget_months = set()
    for row in budgets:
        market, channel, when = row["Market"], row["Channel"], date.fromisoformat(row["Month Start"])
        assert market in market_region and channel in channel_names
        assert when.day == 1 and 2024 <= when.year <= 2026
        budget_months.add(when)
        amount = D(row["Budget Amount"])
        assert amount > 0 and D(row["Sales Response"]) > 0
        annual[when.year]["budget"] += amount
        if when.year == 2025:
            channel_2025[channel]["budget"] += amount
            cell = cells[market, channel]
            cell["budget"] += amount
            old = cell.get("response", D(row["Sales Response"]))
            assert old == D(row["Sales Response"])
            cell["response"] = old
    assert len(budget_months) == 36
    assert len(budgets) == 36 * len(geo) * len(channels)
    distinct(sales, "Order ID", "Line ID")
    for row in sales:
        when = date.fromisoformat(row["Sale Date"])
        market, channel, sku = row["Market"], row["Channel"], row["SKU"]
        assert market in market_region and channel in channel_names and sku in product_exposure
        assert date(2024, 1, 1) <= when <= date(2026, 12, 31)
        assert 0 <= int(row["Returned Units"]) <= int(row["Units"])
        cost = {column: D(row[column]) for column in SALES_COLUMNS[8:]}
        assert all(value >= 0 for value in cost.values())
        assert cost["Exposed Inbound Freight"] == (cost["Inbound Freight"] if product_exposure[sku] else 0)
        details = (when, market, channel)
        assert orders.setdefault(row["Order ID"], details) == details
        net = cost["Gross Sales"] - cost["Discounts"] - cost["Return Value"]
        assert net >= 0
        before = net - sum(cost[key] for key in ["Product Cost", "Inbound Freight", "Domestic Logistics", "Channel Fees"])
        amounts = {"net sales": net, "before budget": before, "inbound freight": cost["Inbound Freight"],
                   "exposed freight": cost["Exposed Inbound Freight"],
                   "domestic logistics": cost["Domestic Logistics"]}
        annual[when.year].update(amounts)
        if when.year == 2025:
            cells[market, channel].update(amounts)
            channel_2025[channel].update(amounts)
    for collection in (annual, channel_2025):
        for metrics in collection.values():
            metrics["profit"] = metrics["before budget"] - metrics["budget"]

    print(f"Reconciled {len(sales):,} sales lines, {len(orders):,} orders, {len(budgets):,} budgets and all dimension keys.")
    for year, totals in sorted(annual.items()):
        print(f"{year}: " + ", ".join(f"{key} RM {value:,.2f}" for key, value in totals.items()))
    for channel, totals in channel_2025.items():
        print(f"2025 {channel}: net sales RM {totals['net sales']:,.2f}, profit RM {totals['profit']:,.2f}")

    for region in regions:
        markets = [market for market, area in market_region.items() if area == region]
        regional_cells = {(market, channel): cells[market, channel] for market in markets for channel in channel_names}
        by_channel = {channel: sum(float(cells[market, channel]["budget"]) for market in markets)
                      for channel in channel_names}
        total_budget = sum(by_channel.values())
        base_profit = sum(float(cell["before budget"] - cell["budget"]) for cell in regional_cells.values())
        base_exposure = sum(float(cell["exposed freight"]) for cell in regional_cells.values())

        def outcome(shares, shock):
            new_budgets, profits, extra_freight = {}, {}, {}
            for key, amounts in regional_cells.items():
                _, channel = key
                before, baseline, sales_value, response, exposure = (
                    float(amounts[col]) for col in ("before budget", "budget", "net sales", "response", "exposed freight")
                )
                assert sales_value > 0
                proposed = total_budget * shares[channel_names.index(channel)] * baseline / by_channel[channel]
                gross_change = 2 * baseline * response * math.log((proposed + baseline) / (2 * baseline))
                volume = max(0, (sales_value + gross_change) / sales_value)
                extra_freight[key] = volume * shock * exposure
                new_budgets[key] = proposed
                profits[key] = volume * before - proposed - extra_freight[key]
            assert close(sum(new_budgets.values()), total_budget)
            return sum(profits.values()), sum(extra_freight.values())

        current = tuple(by_channel[channel] / total_budget for channel in channel_names)
        assert close(outcome(current, 0)[0], base_profit)
        assert close(outcome(current, .4)[0], base_profit - .4 * base_exposure)
        assert close(outcome(current, .4)[1], .4 * base_exposure)
        for shares in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (.48, .32, .20)):
            base, _ = outcome(shares, 0)
            shocked, freight = outcome(shares, 1)
            assert freight > 0 and close(base - shocked, freight)
        grid = [(retail, site, 100 - retail - site)
                for retail in range(0, 101, 5) for site in range(0, 101 - retail, 5)]
        print(f"{region}: baseline RM {base_profit:,.2f}, budget RM {total_budget:,.2f}, "
              f"shares {' / '.join(f'{value:.1%}' for value in current)}")
        for shock in (0, .4, 1):
            best = max(grid, key=lambda mix: outcome(tuple(part / 100 for part in mix), shock)[0])
            gain = outcome(tuple(part / 100 for part in best), shock)[0] - (base_profit - shock * base_exposure)
            retail, site, market = best
            online_site = round(site / (site + market) * 100) if site + market else 0
            trial = (retail / 100, (1 - retail / 100) * online_site / 100,
                     (1 - retail / 100) * (1 - online_site / 100))
            trial_gain = outcome(trial, shock)[0] - (base_profit - shock * base_exposure)
            print(f"  Freight +{shock:.0%}: grid best {best}%, uplift RM {gain:,.2f}. "
                  f"Sliders {retail}/{online_site}, uplift RM {trial_gain:,.2f}.")

if __name__ == "__main__":
    validate()
