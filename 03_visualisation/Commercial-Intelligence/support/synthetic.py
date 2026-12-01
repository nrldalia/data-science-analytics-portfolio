"""Deterministic source data for the fictional Commercial Intelligence case."""
import calendar
import csv
import io
import random

GEOGRAPHY = [
    ("Central", [("Selangor", 1.50), ("Kuala Lumpur", 1.33), ("Putrajaya", .35)]),
    ("Northern", [("Perlis", .30), ("Kedah", .84), ("Penang", 1.12), ("Perak", .90)]),
    ("Southern", [("Negeri Sembilan", .63), ("Melaka", .58), ("Johor", 1.34)]),
    ("East Coast", [("Kelantan", .67), ("Terengganu", .59), ("Pahang", .82)]),
    ("East Malaysia", [("Sabah", .96), ("Sarawak", .99), ("Labuan", .31)]),
]
CHANNELS = [
    ("Retail partners", "Brick-and-mortar"),
    ("Brand website", "Online"),
    ("Online marketplaces", "Online"),
]
PRODUCTS = [
    ("P01", "Daily Barrier Cleanser", "Skincare", "Japan", 52, 17, 1.35, False),
    ("P02", "Hydrating Face Mist", "Skincare", "United Arab Emirates", 64, 21, 5.80, True),
    ("P03", "Vitamin C Serum", "Skincare", "South Korea", 99, 32, 1.55, False),
    ("P04", "Tinted Lip Balm", "Makeup", "South Korea", 46, 14, .85, False),
    ("P05", "Soft Matte Tint", "Makeup", "Japan", 67, 21, 1.05, False),
    ("P06", "Rose Body Oil", "Body care", "United Arab Emirates", 89, 28, 8.40, True),
    ("P07", "Daily Hand Cream", "Body care", "Thailand", 39, 11, .65, False),
    ("P08", "Amber Eau de Parfum", "Fragrance", "United Arab Emirates", 149, 47, 12.50, True),
    ("P09", "Citrus Eau de Parfum", "Fragrance", "France", 129, 42, 4.00, False),
]
RESPONSES = [
    (2.34, 3.22, 2.49),
    (3.15, 2.74, 2.23),
    (2.91, 2.86, 2.55),
    (2.62, 2.20, 2.95),
    (2.89, 2.37, 3.12),
]
SALES_COLUMNS = ["Order ID", "Line ID", "Sale Date", "Market", "Channel", "SKU",
                 "Units", "Returned Units", "Gross Sales", "Discounts", "Return Value",
                 "Product Cost", "Inbound Freight", "Exposed Inbound Freight",
                 "Domestic Logistics", "Channel Fees"]
BUDGET_COLUMNS = ["Month Start", "Market", "Channel", "Budget Amount", "Sales Response"]

def money(value):
    return round(value, 2)

def sources():
    rng = random.Random(65902)
    geography, sales, budgets = [], [], []
    retained_mix = (.44, .31, .25)
    sequence = 0
    for region_index, (region, markets) in enumerate(GEOGRAPHY):
        for market, size in markets:
            geography.append((market, region))
            for year in range(2024, 2027):
                for month in range(1, 13):
                    raya = {2024: 4, 2025: 3, 2026: 3}[year]
                    seasonal = 1.21 if month == raya else 1.0
                    for channel_index, (channel, _) in enumerate(CHANNELS):
                        online = channel_index > 0
                        campaign = 1.33 if online and month in (11, 12) else seasonal
                        channel_scale = (1.23, .96, 1.09)[channel_index]
                        growth = (1, 1.11, 1.24)[year - 2024]
                        east = region_index == 4
                        month_start = f"{year}-{month:02d}-01"
                        budget = money(425 * size * growth * campaign *
                                       retained_mix[channel_index] * (1 + .03 * region_index))
                        budgets.append((month_start, market, channel, budget,
                                        RESPONSES[region_index][channel_index]))
                        count = max(7, round(15 * size * channel_scale * growth * campaign))
                        for order_index in range(count):
                            sequence += 1
                            day = rng.randint(1, calendar.monthrange(year, month)[1])
                            order = f"O{sequence:07d}"
                            # A share of orders contain two separate product lines.
                            count_lines = 2 if rng.random() < .22 else 1
                            mix = ([10, 12, 12, 6, 6, 12, 5, 17, 8] if channel_index == 0 else
                                   [16, 4, 15, 10, 9, 4, 9, 3, 5] if channel_index == 1 else
                                   [12, 5, 11, 13, 12, 6, 10, 5, 5])
                            products = rng.choices(PRODUCTS, weights=mix, k=count_lines)
                            for line, product in enumerate(products, 1):
                                sku, _, _, _, price, unit_cost, freight_rate, exposed = product
                                units = rng.choices([1, 2, 3, 4], [60, 27, 10, 3])[0]
                                returned = rng.randint(1, units) if rng.random() < (.035, .045, .067)[channel_index] else 0
                                gross = money(price * units)
                                discount_rate = (.25, .09, .16)[channel_index] + (.05 if campaign > 1 else 0)
                                discount = money(gross * (discount_rate + rng.uniform(-.02, .02)))
                                returns = money((gross - discount) * returned / units)
                                net = money(gross - discount - returns)
                                # Restockable returns recover some product cost.
                                product_cost = money(unit_cost * (units - .75 * returned))
                                # Synthetic 2026 cost pressure. Scenario shocks are separate.
                                observed_factor = (1.23 if exposed else 1.06) if year == 2026 else 1.0
                                freight = money(freight_rate * units * observed_factor)
                                moving_cost = (2.25, 7.25, 5.70)[channel_index] * (1.55 if east else 1)
                                logistics = money((moving_cost * (1 + .45 * bool(returned))) / count_lines)
                                fees = money(net * (.031, .042, .155)[channel_index])
                                sales.append((order, f"{order}-{line}", f"{year}-{month:02d}-{day:02d}",
                                              market, channel, sku, units, returned, gross, discount,
                                              returns, product_cost, freight,
                                              freight if exposed else 0, logistics, fees))
    products = [(sku, name, category, origin, exposed)
                for sku, name, category, origin, _, _, _, exposed in PRODUCTS]
    return geography, CHANNELS, products, budgets, sales

def csv_source(columns, rows):
    stream = io.StringIO()
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(columns)
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")
