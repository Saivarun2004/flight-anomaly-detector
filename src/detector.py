import numpy as np

class AnomalyDetector:
    """Detects anomalies in flight parameters using Z-score and IQR methods."""

    def __init__(self, data):
        self.data = data.copy()
        self.anomalies = {}

    def zscore_detect(self, column, threshold=3.0):
        """Flag values more than `threshold` standard deviations from mean."""
        col = self.data[column]
        mean = col.mean()
        std = col.std()
        z_scores = (col - mean) / std
        mask = z_scores.abs() > threshold
        self.anomalies[column] = self.data[mask].copy()
        self.anomalies[column]['anomaly_type'] = 'zscore'
        print(f"[Z-Score] {column}: {mask.sum()} anomalies found")
        return self

    def iqr_detect(self, column):
        """Flag values outside 1.5x the interquartile range."""
        col = self.data[column]
        Q1 = col.quantile(0.25)
        Q3 = col.quantile(0.75)
        IQR = Q3 - Q1
        mask = (col < Q1 - 1.5 * IQR) | (col > Q3 + 1.5 * IQR)
        self.anomalies[f"{column}_iqr"] = self.data[mask].copy()
        self.anomalies[f"{column}_iqr"]['anomaly_type'] = 'iqr'
        print(f"[IQR] {column}: {mask.sum()} anomalies found")
        return self

    def get_anomalies(self):
        return self.anomalies