import pandas as pd


def create_features(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()
    # Domain-specific feature placeholder: keeps demo simple and explainable.
    data['is_night_transaction'] = data['hour'].apply(lambda x: 1 if x <= 5 else 0)
    return data
