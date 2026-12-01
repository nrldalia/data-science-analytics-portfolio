# Commercial Intelligence

A native Power BI portfolio case for a fictional beauty brand selling imported finished products in Malaysia. The decision is how to allocate a fixed commercial budget among brick-and-mortar retail partners, the brand’s website, and online marketplaces. The data, demand responses, and freight assumptions are synthetic. The freight scenario takes inspiration from disruptions such as those around the Strait of Hormuz. Its costs and route exposure are modelling assumptions.

## Open the report

Keep `Commercial.pbip`, `Commercial.Report`, and `Commercial.SemanticModel` together. Open `Commercial.pbip` in a current Windows release of Power BI Desktop that supports PBIP, PBIR, and TMDL, then select **Home → Refresh**. Enable the project and enhanced report formats in **Options → Preview features** if your Desktop release requires them. Power Query reads compressed CSV snapshots embedded in the model, so refresh uses no external files or credentials.

| Page | What to demonstrate |
|---|---|
| Executive Overview | Compare channel contribution, review monthly seasonality, and use the annual table to assess sales growth against freight and contribution margin. |
| Regional Performance | Compare the five regions by channel. Expand a region in the matrix to show its states and federal territories. Retail uses store location. Online uses delivery destination. |
| Budget Simulator | Select one region, split the fixed 2025 budget, change the exposed freight cost, and compare the proposed and current mixes at the same freight rate. Review the channel and state breakdowns before acting. |

## Suggested portfolio walkthrough

1. Start on **Executive Overview**. In 2025, retail partners generated the largest contribution profit at **RM145,731**. The website generated **RM142,169** on **RM339,460** in net sales, about 18% less net sales than retail. The 2026 synthetic results show inbound freight rising from **RM63,290** to **RM83,722** while contribution margin falls from **35.2%** to **34.0%**.
2. Go to **Budget Simulator** and select **Central**. Set retail to **30%**, website share of online to **79%**, and freight to **0%**. The resulting mix allocates 30% to retail, 55.3% to the website, and 14.7% to marketplaces. It improves modelled profit by about **RM1,427** on the same **RM18,872** budget. For this synthetic case, pilot a shift toward the website and measure the sales response before rolling it out.
3. Switch to **Northern**. At **0%** freight, try **55% retail** and **89% website share of online** for about **RM1,124** in reallocation gain. At **+40%** freight, try **50% retail** and **80% website share of online** for about **RM1,058** in gain against the current mix at the same freight rate. Re-test greater retail spend when inbound freight rises. In the East Coast, the tested allocations yield only small gains, which supports keeping the current allocation pending better evidence.

These are trial allocations from a five-percentage-point candidate grid, translated to the report's whole-percentage slider inputs. The scenario assumes prices, product mix, and per-sale cost rates remain constant within each state and channel. Treat the trial results as inputs to an investment decision.

## Model and calculations

- `Sales` contains one row per order line with gross sales, discounts, returns, product cost, inbound freight, direct channel fees, and domestic logistics. `Budget` contains one row per month, state or federal territory, and channel. Both are in MYR.
- `Calendar`, `Geography`, and `Channel` filter both facts through single-direction, one-to-many relationships. `Product` filters sales. Budget is held at channel and geographic level, so it is not allocated to products. The three slider tables are disconnected. Power Query decodes and types the source data and builds the date dimension.
- Net sales are gross sales less discounts and returns. Contribution profit deducts product cost, inbound freight, domestic logistics, channel fees, and commercial budget. Budget is deducted once. Year-over-year measures compare the same months.
- Regional channel budget equals the selected region’s 2025 budget multiplied by the scenario channel share. This amount is distributed to markets by each market’s share of that channel’s baseline budget within the region.
- The model applies diminishing sales response at state and channel level. With current budget `B`, proposed budget `P`, and assumed response `r` in ringgit of net sales per ringgit of spend near the baseline, the change in sales is `2 × B × r × ln((P + B) / (2 × B))`. Projected sales are floored at zero. The resulting volume multiplier scales baseline sales and direct costs. The freight slider increases the exposed part of inbound freight before that scaling.
- **Change vs 2025 baseline** includes both freight and mix effects. **Gain from reallocation** compares the proposed and current mixes under the same freight shock. Clearing both allocation sliders uses the exact regional baseline shares.

## Validation

Run `python support/validate_data.py` to reconcile the embedded data against the deterministic generator and SHA-256 source manifest. It checks unique keys, fact-to-dimension joins, return bounds, exposure flags, totals, budget conservation at slider extremes, baseline equivalence, and the response to higher freight. It also prints annual reconciliation totals and trial allocations for every region.

| Year | Net sales | Contribution profit | Inbound freight |
|---|---:|---:|---:|
| 2024 | RM978,144.78 | RM341,250.38 | RM57,779.75 |
| 2025 | RM1,093,940.08 | RM385,311.41 | RM63,289.95 |
| 2026 | RM1,213,443.29 | RM412,518.08 | RM83,721.67 |

The project was checked in Linux with Microsoft’s TMDL deserializer and Power Query parser, published PBIR schemas for the page and visual definitions, and the independent Python reconciliation. The Windows Desktop acceptance check is pending. After refreshing there, confirm the KPI totals, expand a region in the matrix, test the three sliders, and verify the walkthrough figures.
