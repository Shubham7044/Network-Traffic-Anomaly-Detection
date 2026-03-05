import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder


def load_data(path):

    df = pd.read_csv(path, low_memory=False)

    # clean column names
    df.columns = df.columns.str.strip()

    return df


def clean_data(df):

    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    df.dropna(inplace=True)

    return df


def encode_labels(df):

    le = LabelEncoder()

    df["Label"] = le.fit_transform(df["Label"])

    return df, le


def prepare_features(df):

    X = df.drop("Label", axis=1)

    y = df["Label"]

    return X, y