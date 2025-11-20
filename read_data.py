import pandas as pd

def read_google_sheet(sheet_url):
    df = pd.read_csv(sheet_url)
    df.columns = df.columns.str.lower()

    if not {'song', 'artist'}.issubset(df.columns):
        raise ValueError("The Google Sheet must contain 'song' and 'artist' columns.")

    df = df[['song', 'artist']].dropna(how='all')
    songs = df.values.tolist()

    return songs, df
