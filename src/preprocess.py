import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

def clean_text(text):
    if pd.isna(text):
        return ""
    return str(text).lower()

def preprocess(df):
    df['journal_text'] = df['journal_text'].apply(clean_text)

    # Fill missing values
    df['sleep_hours'] = df['sleep_hours'].fillna(df['sleep_hours'].mean())
    df['energy_level'] = df['energy_level'].fillna(3)
    df['stress_level'] = df['stress_level'].fillna(3)

    return df