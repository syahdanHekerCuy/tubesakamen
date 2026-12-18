def load_dataset():
    df = pd.read_csv("data/populasi_indonesia_bps.csv")

    df["tahun"] = pd.to_numeric(df["tahun"], errors="coerce")
    df["populasi_juta_jiwa"] = pd.to_numeric(
        df["populasi_juta_jiwa"],
        errors="coerce"
    )

    df = df.dropna()
    df = df.sort_values("tahun")
    df = df.reset_index(drop=True)

    return df


def tampilkan_dataset(df):
    print("\n===== DATA POPULASI INDONESIA =====")
    print(df.to_string(index=False))