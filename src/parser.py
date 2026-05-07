import pandas as pd
import json
import os

class FlightDataParser:
    """Parses flight data from CSV or JSON into a clean DataFrame."""

    def __init__(self, filepath):
        self.filepath = filepath
        self.data = None

    def load(self):
        ext = os.path.splitext(self.filepath)[1].lower()
        if ext == '.csv':
            self.data = pd.read_csv(self.filepath)
        elif ext == '.json':
            with open(self.filepath, 'r') as f:
                raw = json.load(f)
            self.data = pd.DataFrame(raw)
        else:
            raise ValueError(f"Unsupported format: {ext}")
        print(f"Loaded {len(self.data)} records from {ext.upper()}")
        return self

    def clean(self):
        before = len(self.data)
        self.data.dropna(inplace=True)
        self.data.drop_duplicates(inplace=True)
        print(f"Cleaned: {before - len(self.data)} rows removed")
        return self

    def get_data(self):
        return self.data