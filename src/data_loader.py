import pandas as pd 
import os
import numpy as np
from datetime import datetime, timedelta, time

def load_csv(file_path):
    df = pd.read_csv(file_path)

    #to replace missing values in encryption_used column
    df['encryption_used'].fillna("None", inplace=True)

    #to inspect first few rows
    print("First 5 rows of the dataset: \n")
    print(df.head())

    #info about columns and data types
    print("\nDataset info: \n")
    print(df.info())

    #Statistical summary of numeric columns
    print("\nStatistical summary: \n")
    print(df.describe())

    #checking missing values 
    print("\nMissing values in each column: \n")
    print(df.isnull().sum())

    return df

def generate_random_timestamps(df, days=7):
    """Based on the criteria of the dataset manual
    - unusual_time_access == 0 -> Normal hours (9 AM - 6 PM)
    - unusual_time_access == 1 -> outside normal hours 
    timestamps would be mapped based on unusual_time_access"""

    timestamps = []

    normal_start = time(9, 0)
    normal_end = time(18, 0)

    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    for index, row in df.iterrows():
        random_date = start_date + timedelta(days=np.random.randint(0, days))

        if row['unusual_time_access']==0:
            #normal working hours
            random_hour = np.random.randint(normal_start.hour, normal_end.hour)

        else:
            #unusual working hours
            if np.random.rand() < 0.5:
                random_hour = np.random.randint(0, normal_start.hour)
            else:
                random_hour = np.random.randint(normal_end.hour, 23)

        random_minute = np.random.randint(0, 60)
        random_second = np.random.randint(0, 60)

        random_timestamp = datetime.combine(random_date.date(), time(random_hour, random_minute, random_second))
        timestamps.append(random_timestamp)

    df['timestamp'] = timestamps
    return df

def preprocess_data(df):
    #encoding using one-hot encoding for nominal columns 
    nominal_cols = ['protocol_type', 'encryption_used', 'browser_type']
    df_encoded = pd.get_dummies(df, columns=nominal_cols, prefix=nominal_cols)

    #derived features (to be added in csv)
    df_encoded['login_success_rate'] = df_encoded['login_attempts'] - df_encoded['failed_logins']
    df_encoded['session_per_packet'] = df_encoded['session_duration'] / df_encoded['network_packet_size']

    return df_encoded



if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(BASE_DIR, "../data/cybersecurity_intrusion_data.csv")

    df = load_csv(file_path)
    df['encryption_used'].fillna('None', inplace=True)
    df = generate_random_timestamps(df)

    #preprocess
    df_processed = preprocess_data(df)

    output_file = os.path.join(BASE_DIR, "../data/timestamps_correction.csv")
    df.to_csv(output_file, index=False)
    df_processed.to_csv(output_file, index=False)
    print(f"\nprocessed dataset saved to {output_file}")
    print("\nSample timestamps with unusual_time_access:\n")
    print(df[['unusual_time_access', 'timestamp']].head())