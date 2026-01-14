import pandas as pd
import os


def save_to_excel(data, file):
    folder = os.path.dirname(file)

    # Auto-create folder if missing
    if folder and not os.path.exists(folder):
        os.makedirs(folder)

    df = pd.DataFrame(data)

    # Arrange columns neatly
    columns_order = ["name", "address", "phone", "website", "rating", "keyword", "location"]
    df = df[[c for c in columns_order if c in df.columns]]

    # Capital headings
    df.columns = [c.upper() for c in df.columns]

    df.to_excel(file, index=False, engine="openpyxl")
