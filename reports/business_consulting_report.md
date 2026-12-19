# Business Consulting Report: OrbitLink Global Intelligence

**Prepared for:** Executive Leadership (CTO, VP Commercial, Supply Chain Director, CFO)  
**Scope:** LEO Satellite Broadband Network Telemetry, Subscriber Economics & Hardware Reliability

## 1. Executive Summary
* **Network operations:** Latency (55.04 ms), packet loss (2.49%), and beam utilization (64.11%) sit near fleet midpoints across visible satellites and gateways, with 16K handover failures.
* **Active subscriber economics:** Residential accounts for 2,797 subscribers (70.44% of the donut) within an active-subscriber commercial view reporting 4K active subscribers, $601.37K MRR, $151.44 ARPU, and 814.09K GB consumed.
* **Hardware reliability:** 3,161 terminals carry RMA records (5K total; 1,056 pending; 50.1% replaced), with batch reliability spanning 61.09% to 64.68%.
* **Fleet & ground footprint:** 50 total satellites (45 active) and 20 gateways support global coverage, led by NA-WEST (6), SA-EAST (4), EU-CENTRAL (3).

## 2. Findings by Dashboard View

### 2.1 Global Network Operations
* **KPIs:** 55.04 ms average latency, 2.49% average packet loss, 64.11% average beam utilization, and 16K handover failures.
* **Visual patterns:** Satellite latency bars (53.90–56.25) and gateway latency bars (54.35–55.72) show tight clustering, with GW-005 appearing as a high-latency outlier, GW-006 low.

### 2.2 Global Subscriber & Commercial Intelligence
* **KPIs:** 4K active subscribers, $601.37K MRR, $151.44 ARPU, and 814.09K GB total data consumed (filtered to active accounts).
* **Visual patterns:** Plan mix splits across Residential (2,797), RV (563), Maritime (385), and Aviation (226) across seven countries; the onboarding line holds roughly 194–258 before dropping to 30 at the right edge in Oct-26.

### 2.3 HW Reliability & RMA Intelligence
* **KPIs:** 5K RMA records, 3,161 terminals with RMA, 1,056 pending RMAs, and 12.40 average shipping days.
* **Visual patterns:** Status splits across Replaced (3K, 50.1%), Closed (1K, 28.78%), and Pending (1K, 21.12%), with ERR-PWR-01 (653 replaced) and ERR-SIG-02 (624 replaced) leading error codes and BATCH-04 lowest on reliability (61.09%).

### 2.4 Satellite Fleet Intelligence
* **KPIs:** 50 total satellites, 45 active satellites, 5K terminals, and 20 gateways.
* **Visual patterns:** Constellation counts show Block-1 (15 active, 2 deorbiting), Block-2 (18 active, 0 deorbiting), and Block-3 (12 active, 3 deorbiting), peaking at orbital plane 7 (8 satellites) and NA-WEST (6 gateways).

## 3. Prioritized Recommendations

| Priority | Action | Owner | Dashboard Metric to Track |
| :--- | :--- | :--- | :--- |
| P1 | Clear the 1,056 pending RMAs and audit BATCH-04 (61.09%) plus ERR-PWR-01 / ERR-SIG-02 replacements. | Supply Chain Director | Pending RMAs, Batch Reliability % |
| P1 | Inspect GW-005 latency behavior  | CTO / NOC | Gateway latency bar |
| P2 | Verify the active-subscriber filter and onboarding tail drop (30) across Commercial visuals. | VP Commercial / BI Lead | Active Subscribers, MRR, Onboarding trend |
| P3 | Validate regional demand before shifting gateway capacity from NA-WEST/SA-EAST toward EU-NORTH. | CTO / Ops | Gateway Distribution & Map |