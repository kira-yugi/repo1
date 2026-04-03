import pandas as pd
import numpy as np

def process_data(input_file):
    df = pd.read_csv(input_file)
    df['normalized'] = (df['value'] - df['value'].mean()) / df['value'].std()
    return df.describe()

def calculate_statistics(data):
    return {
        'mean': np.mean(data),
        'median': np.median(data),
        'std': np.std(data)
    }

if __name__ == '__main__':
    print('Data processing utilities loaded')