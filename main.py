import numpy as np
import pandas as pd
from src.parser import FlightDataParser
from src.detector import AnomalyDetector
from src.visualizer import FlightVisualizer

# --- Generate synthetic FDR-style data (skip if using real CSV) ---
np.random.seed(42)
n = 500
data = {
    'timestamp': pd.date_range('2024-01-01', periods=n, freq='5s'),
    'altitude_ft': np.random.normal(35000, 200, n),
    'airspeed_kts': np.random.normal(480, 15, n),
    'vertical_rate_fpm': np.random.normal(0, 100, n),
}

# Inject artificial anomalies so the detector actually finds something
data['altitude_ft'][100] = 28000   # sudden altitude drop
data['altitude_ft'][250] = 42000   # spike
data['airspeed_kts'][180] = 750    # overspeed
data['vertical_rate_fpm'][300] = 4500  # extreme climb rate

df = pd.DataFrame(data)
df.to_csv('data/synthetic_flight.csv', index=False)
df.to_json('data/synthetic_flight.json', orient='records', indent=2)
print("Synthetic data generated and saved as CSV + JSON")

# --- Run the pipeline ---
parser = FlightDataParser('data/synthetic_flight.csv')
clean_data = parser.load().clean().get_data()

detector = AnomalyDetector(clean_data)
detector.zscore_detect('altitude_ft') \
        .zscore_detect('airspeed_kts') \
        .iqr_detect('vertical_rate_fpm')

anomalies = detector.get_anomalies()

viz = FlightVisualizer(clean_data, anomalies)
viz.plot_parameter('altitude_ft', 'altitude_ft')
viz.plot_parameter('airspeed_kts', 'airspeed_kts')
viz.plot_parameter('vertical_rate_fpm', 'vertical_rate_fpm_iqr')