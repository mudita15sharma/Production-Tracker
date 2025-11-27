import json
import pandas as pd
from pathlib import Path

DATA_FILE = "production_data.json"

def save_data(scenes, shots, call_sheets, continuity):
    """Save all data to JSON file"""
    data = {
        'scenes': scenes.to_dict('records'),
        'shots': shots.to_dict('records'),
        'call_sheets': call_sheets.to_dict('records'),
        'continuity': continuity.to_dict('records')
    }
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def load_data():
    """Load data from JSON file"""
    if Path(DATA_FILE).exists():
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
        return (
            pd.DataFrame(data['scenes']),
            pd.DataFrame(data['shots']),
            pd.DataFrame(data['call_sheets']),
            pd.DataFrame(data['continuity'])
        )
    return None, None, None, None