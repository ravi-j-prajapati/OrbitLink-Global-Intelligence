# Business Requirements Document (BRD): OrbitLink Global Intelligence

## 1. Project Overview
**OrbitLink Global Intelligence** is an enterprise data analytics platform for a Low-Earth Orbit (LEO) satellite broadband operator. The system aggregates telemetry, subscriber usage, hardware lifecycle logs, and financial capital expenditure to provide executive visibility into global network performance, operational efficiency, and unit economics.

## 2. Target Audience & Stakeholders
* **Chief Technology Officer (CTO) & Network Operations Center (NOC):** Monitor satellite latency, beam congestion, handover reliability, and gateway backhaul utilization.
* **VP of Commercial & Subscriber Growth:** Track tier migration, Average Revenue Per User (ARPU), geographic adoption, and Fair Use Policy (FUP) triggers.
* **Supply Chain & Logistics Director:** Audit terminal activation lag, hardware failure rates (RMA) by manufacturing batch, and inventory carrying costs.
* **Chief Financial Officer (CFO):** Analyze infrastructure amortization cost per subscriber and gross margin per service tier.

## 3. Scope & Dimensional Framework
* **Data Scale:** 100,000 core transaction/telemetry records optimized for local relational performance, cross-validation in Excel, and enterprise modeling in Power BI and Tableau.
* **Core Modules:**
  1. *Satellite Constellation & Telemetry Module*
  2. *Subscriber Usage & Traffic Shaping Module*
  3. *Hardware Supply Chain & Terminal Lifecycle Module*
  4. *Infrastructure Financial P&L Module*

## 4. Key Performance Indicators (KPIs)
* **Average Latency & Jitter:** Measure round-trip time (RTT) stability across orbital planes.
* **Beam Capacity Utilization (%):** Detect localized cell overloading during peak hours.
* **Handover Failure Count:** Track connection drops during inter-satellite handovers.
* **Activation Lag:** Days elapsed between terminal shipping and initial network handshake.
* **RMA Defect Rate (%):** Percentage of hardware returns by batch ID and firmware version.
* **Amortization Cost per Subscriber:** Total constellation CapEx distributed across active regional user bases.

## 5. Dimensional Architecture (Star Schema Design)
The database follows a strict Star Schema layout optimized for analytical queries, window functions, and BI semantic model building in Power BI and Tableau.

```text
                        ┌────────────────────────┐
                        │     dim_satellites     │
                        └───────────┬────────────┘
                                    │ 1
                                    │
                                    │ M
┌────────────────────────┐      ┌───┴────────────────────┐      ┌────────────────────────┐
│     dim_gateways       │◄─────┤ fact_network_telemetry │      │    dim_subscribers     │
└───────────┬────────────┘ 1    └────────────────────────┘      └───────────┬────────────┘
            │ 1                                                             │ 1
            │                                                               │
            │ M                                                             │ M
┌────────────────────────┐                                          ┌───────┴────────────────┐
│  fact_gateway_backhaul │                                          │     dim_terminals      │
└────────────────────────┘                                          └───────┬────────┬───────┘
                                                                            │ 1      │ 1
                                                                            │        │
                                                                            │ M      │ M
                                                                    ┌───────┴──────┐ ┌──────┴────────────────┐
                                                                    │fact_hardware_│ │fact_subscriber_usage  │
                                                                    │     rma      │ └───────────────────────┘
                                                                    └──────────────┘
```
### Tier 1: Dimensions (dim_*)
1. ` dim_satellites `
- **Purpose:** Stores the master inventory of the Low-Earth Orbit (LEO) satellite constellation. It groups satellites by orbital planes, deployment batches, launch timelines, and active operational status to enable spatial and cohort-based telemetry analysis.
- **Primary Key:** `satellite_id` (VARCHAR)
- **Attributes:** `constellation_batch`, `orbital_plane`, `launch_date`, `status`

2. `dim_gateways`
- **Purpose:** Acts as the directory for ground stations (earth stations/gateways) that bridge satellite space-to-ground links with terrestrial fiber backbones. It tracks geographical regions and baseline fiber transmission costs.
- **Primary Key:** `gateway_id` (VARCHAR)
- **Attributes:** `gateway_name`, `region_code`, `terrestrial_fiber_cost_per_gb`

3. `dim_subscribers`
- **Purpose:** Houses customer account profiles and service tiers (Residential, RV, Maritime, Aviation). It is the core dimension used to analyze Average Revenue Per User (ARPU), subscriber growth, and tier migration dynamics.
- **Primary Key:** `subscriber_id` (VARCHAR)
- **Attributes:** `service_plan` (Residential, RV, Maritime, Aviation), `country_code`, `activation_date`, `monthly_subscription_fee`

4. `dim_terminals`
- **Purpose:** Tracks user hardware units (dishes, routers, kits) assigned to subscribers. It links hardware manufacturing batches, factory ship dates, and deployment timelines directly to customer accounts.
- **Primary Key:** `terminal_id` (VARCHAR)
- **Foreign Key:** `subscriber_id` references `dim_subscribers`(`subscriber_id`)
- Attributes: `hardware_batch_id`, `manufacturing_date`, `shipping_date`

### Tier 2: Fact Tables (fact_*)

1. `fact_network_telemetry`
- **Purpose:** Captures high-frequency network performance metrics (latency, jitter, packet loss, beam utilization, and handover failures) linking active satellites and ground gateways over time.
- **Primary Key:** `telemetry_id` (INT)
- **Foreign Keys:** `satellite_id`, `gateway_id`
- **Measures:** `timestamp`, `avg_latency_ms`, `jitter_ms`, `packet_loss_pct`, `beam_capacity_utilization_pct`, `handover_failure_count`

2. `fact_subscriber_usage`
- **Purpose:** Records daily subscriber data consumption sessions, monitoring traffic shaping flags such as peak-hour congestion and Fair Use Policy (FUP) triggers.
- **Primary Key:** `usage_id` (INT)
- **Foreign Keys:** `subscriber_id` references `dim_subscribers`(`subscriber_id`)
- **Measures:** `date`, `data_consumed_gb`, `peak_hour_congestion_flag`, `fup_triggered_flag`

3. `fact_hardware_rma`
- **Purpose:** Logs hardware failure events and Return Merchandise Authorizations (RMA) tied to specific user terminals. It allows supply chain audits to track defect rates across manufacturing batches and error codes.
- **Primary Key:** `rma_id` (INT)
- **Foreign Keys:** `terminal_id` references `dim_terminals`(`terminal_id`)
- **Measures:** `failure_date`, `error_code`, `rma_status`

