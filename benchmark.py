def benchmark_iterative(n, jumlah_pengujian=10):
    total_waktu = 0

    for i in range(jumlah_pengujian):
        mulai = time.perf_counter()
        hasil = fibonacci_iterative(n)
        selesai = time.perf_counter()

        total_waktu += selesai - mulai

    rata_rata = total_waktu / jumlah_pengujian

    return hasil, rata_rata


def benchmark_recursive(n, jumlah_pengujian=10):
    total_waktu = 0

    for i in range(jumlah_pengujian):
        mulai = time.perf_counter()
        hasil = fibonacci_recursive(n)
        selesai = time.perf_counter()

        total_waktu += selesai - mulai

    rata_rata = total_waktu / jumlah_pengujian

    return hasil, rata_rata


def jalankan_benchmark():
    print("\n===== BENCHMARK ALGORITMA =====")

    daftar_n = [0, 5, 10, 15, 20]

    for n in daftar_n:
        hasil_i, waktu_i = benchmark_iterative(n)
        hasil_r, waktu_r = benchmark_recursive(n)

        print("\nNilai n:", n)
        print("Hasil Fibonacci:", hasil_i)
        print("Waktu Iteratif:", waktu_i, "detik")
        print("Waktu Rekursif:", waktu_r, "detik")

