def perbandingan_pertumbuhan(df):
    jumlah_data = len(df)

    indeks = list(range(jumlah_data))

    nilai_fibonacci = []

    for i in indeks:
        nilai_fibonacci.append(fibonacci_iterative(i))

    perbandingan = df.copy()

    perbandingan["indeks"] = indeks
    perbandingan["fibonacci"] = nilai_fibonacci

    populasi_awal = perbandingan[
        "populasi_juta_jiwa"
    ].iloc[0]

    perbandingan["populasi_indeks"] = (
        perbandingan["populasi_juta_jiwa"] / populasi_awal
    ) * 100

    if jumlah_data > 1:
        pembagi = nilai_fibonacci[1]
    else:
        pembagi = 1

    if pembagi == 0:
        pembagi = 1

    perbandingan["fibonacci_indeks"] = [
        (nilai / pembagi) * 100
        for nilai in nilai_fibonacci
    ]

    print("\n===== PERBANDINGAN PERTUMBUHAN =====")

    print(
        perbandingan[
            [
                "tahun",
                "populasi_indeks",
                "fibonacci_indeks"
            ]
        ].round(3).to_string(index=False)
    )

    print(
        "\nCatatan: Fibonacci hanya digunakan sebagai "
        "ilustrasi perbandingan pola pertumbuhan, "
        "bukan sebagai prediksi jumlah penduduk."
    )

    return perbandingan