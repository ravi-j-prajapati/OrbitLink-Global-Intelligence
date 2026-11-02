import os
import random
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

def generate_csv_data():
    print("🚀 Starting synthetic data generation for OrbitLink Global Intelligence...")
    
    output_dir = os.path.join("data_pipeline", "raw")
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. dim_satellites (50 satellites)
    sat_batches = ['Block-1', 'Block-2', 'Block-3']
    sat_statuses = ['Active', 'Deorbiting', 'Failed']
    satellites = []
    for i in range(1, 51):
        sat_id = f"SAT-{i:03d}"
        satellites.append({
            'satellite_id': sat_id,
            'constellation_batch': random.choice(sat_batches),
            'orbital_plane': random.randint(1, 10),
            'launch_date': (datetime.now() - timedelta(days=random.randint(100, 1000))).strftime('%Y-%m-%d'),
            'status': random.choices(sat_statuses, weights=[85, 10, 5])[0]
        })
    df_satellites = pd.DataFrame(satellites)
    df_satellites.to_csv(os.path.join(output_dir, 'dim_satellites.csv'), index=False, lineterminator='\n')

    # 2. dim_gateways (20 gateways)
    regions = ['NA-EAST', 'NA-WEST', 'EU-CENTRAL', 'EU-NORTH', 'AP-SOUTH', 'SA-EAST', 'AF-NORTH']
    gateways = []
    for i in range(1, 21):
        gw_id = f"GW-{i:03d}"
        gateways.append({
            'gateway_id': gw_id,
            'gateway_name': f"Gateway Station {i}",
            'region_code': random.choice(regions),
            'latitude': round(random.uniform(-60.0, 75.0), 6),
            'longitude': round(random.uniform(-180.0, 180.0), 6),
            'terrestrial_fiber_cost_per_gb': round(random.uniform(0.02, 0.08), 4)
        })
    df_gateways = pd.DataFrame(gateways)
    df_gateways.to_csv(os.path.join(output_dir, 'dim_gateways.csv'), index=False, lineterminator='\n')

    # 3. dim_subscribers (5,000 subscribers)
    plans = ['Residential', 'RV', 'Maritime', 'Aviation']
    account_statuses = ['Active', 'Suspended', 'Churned']
    countries = ['USA', 'CAN', 'GBR', 'DEU', 'AUS', 'BRA', 'JPN']
    subscribers = []
    for i in range(1, 5001):
        sub_id = f"SUB-{i:05d}"
        plan = random.choices(plans, weights=[70, 15, 10, 5])[0]
        status = random.choices(account_statuses, weights=[80, 10, 10])[0]
        fee = 110.00 if plan == 'Residential' else (150.00 if plan == 'RV' else (250.00 if plan == 'Maritime' else 500.00))
        subscribers.append({
            'subscriber_id': sub_id,
            'service_plan': plan,
            'account_status': status,
            'country_code': random.choice(countries),
            'activation_date': (datetime.now() - timedelta(days=random.randint(30, 700))).strftime('%Y-%m-%d'),
            'monthly_subscription_fee': fee
        })
    df_subscribers = pd.DataFrame(subscribers)
    df_subscribers.to_csv(os.path.join(output_dir, 'dim_subscribers.csv'), index=False, lineterminator='\n')

    # 4. dim_terminals (5,000 terminals - 1:1 with subscribers)
    terminals = []
    for idx, sub in df_subscribers.iterrows():
        term_id = f"TERM-{idx+1:05d}"
        mfg_date = datetime.strptime(sub['activation_date'], '%Y-%m-%d') - timedelta(days=random.randint(15, 60))
        ship_date = mfg_date + timedelta(days=random.randint(5, 20))
        terminals.append({
            'terminal_id': term_id,
            'subscriber_id': sub['subscriber_id'],
            'hardware_batch_id': f"BATCH-{random.randint(1, 5):02d}",
            'manufacturing_date': mfg_date.strftime('%Y-%m-%d'),
            'shipping_date': ship_date.strftime('%Y-%m-%d')
        })
    df_terminals = pd.DataFrame(terminals)
    df_terminals.to_csv(os.path.join(output_dir, 'dim_terminals.csv'), index=False, lineterminator='\n')

    # 5. fact_network_telemetry (~60,000 rows)
    telemetry = []
    start_time = datetime.now() - timedelta(days=30)
    for i in range(1, 60001):
        timestamp = start_time + timedelta(minutes=random.randint(0, 43200))
        telemetry.append({
            'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
            'satellite_id': random.choice(df_satellites['satellite_id']),
            'gateway_id': random.choice(df_gateways['gateway_id']),
            'avg_latency_ms': round(random.uniform(25.0, 85.0), 2),
            'jitter_ms': round(random.uniform(2.0, 15.0), 2),
            'packet_loss_pct': round(random.uniform(0.0, 5.0), 2),
            'beam_capacity_utilization_pct': round(random.uniform(30.0, 98.0), 2),
            'handover_failure_count': random.choices([0, 1, 2, 3], weights=[80, 15, 4, 1])[0]
        })
    df_telemetry = pd.DataFrame(telemetry)
    df_telemetry.to_csv(os.path.join(output_dir, 'fact_network_telemetry.csv'), index=False, lineterminator='\n')

    # 6. fact_subscriber_usage (~35,000 rows)
    usage = []
    base_date = datetime.now().date() - timedelta(days=30)
    for i in range(1, 35001):
        u_date = base_date + timedelta(days=random.randint(0, 30))
        usage.append({
            'date': u_date.strftime('%Y-%m-%d'),
            'subscriber_id': random.choice(df_subscribers['subscriber_id']),
            'data_consumed_gb': round(random.uniform(1.5, 45.0), 2),
            'peak_hour_congestion_flag': int(random.choices([True, False], weights=[30, 70])[0]),
            'fup_triggered_flag': int(random.choices([True, False], weights=[5, 95])[0])
        })
    df_usage = pd.DataFrame(usage)
    df_usage.to_csv(os.path.join(output_dir, 'fact_subscriber_usage.csv'), index=False, lineterminator='\n')

    # 7. fact_hardware_rma (~5,000 rows)
    rma = []
    error_codes = ['ERR-PWR-01', 'ERR-SIG-02', 'ERR-THERM-03', 'ERR-MOT-04']
    rma_statuses = ['Pending', 'Replaced', 'Closed']
    for i in range(1, 5001):
        fail_date = datetime.now().date() - timedelta(days=random.randint(1, 30))
        rma.append({
            'terminal_id': random.choice(df_terminals['terminal_id']),
            'failure_date': fail_date.strftime('%Y-%m-%d'),
            'error_code': random.choice(error_codes),
            'rma_status': random.choices(rma_statuses, weights=[20, 50, 30])[0]
        })
    df_rma = pd.DataFrame(rma)
    df_rma.to_csv(os.path.join(output_dir, 'fact_hardware_rma.csv'), index=False, lineterminator='\n')

    print(f"🎉 Successfully generated all CSV datasets inside '{output_dir}/'!")

if __name__ == '__main__':
    generate_csv_data()