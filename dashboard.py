# =========================================================
# 1. DASHBOARD / RINGKASAN DATASET
# =========================================================

def dashboard(df):
    tahun_awal = df["tahun"].iloc[0]
    tahun_akhir = df["tahun"].iloc[-1]

    populasi_awal = df["populasi_juta_jiwa"].iloc[0]
    populasi_akhir = df["populasi_juta_jiwa"].iloc[-1]

    total_pertumbuhan = populasi_akhir - populasi_awal

    print("\n===== DASHBOARD =====")
    print("Total Data:", len(df))
    print("Tahun Awal:", tahun_awal)
    print("Tahun Akhir:", tahun_akhir)
    print("Populasi Awal:", populasi_awal, "juta jiwa")
    print("Populasi Akhir:", populasi_akhir, "juta jiwa")
    print("Perubahan Populasi:", total_pertumbuhan, "juta jiwa")


