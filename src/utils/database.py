import pandas as pd
import os

def save_to_csv(data, filepath="data/processed/prices.csv"):
    df = pd.DataFrame([data])
    header = not os.path.exists(filepath)
    df.to_csv(filepath, mode='a', index=False, header=header)