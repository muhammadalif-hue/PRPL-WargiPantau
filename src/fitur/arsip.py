from fitur.buatLaporan import dataLaporan, statusOptions

statusSelesai = statusOptions[-1] #status terakhir di daftar = selesai

def ambilLaporanSaya(namaPelapor, lihatSemua):
    # lihatSemua=True -> admin/superadmin, semua laporan dari seluruh pelapor
    # lihatSemua=False -> pelapor, hanya laporan miliknya sendiri
    if lihatSemua:
        return list(dataLaporan)
    return [x for x in dataLaporan if x["pelapor"] == namaPelapor]

def tampilkanLaporan(daftar):
    if len(daftar) == 0:
        print("\n=[Tidak ada data.]")
        return
    for item in daftar:
        print(item["id"], "|", item["judul"], "|", item["lokasi"], "|", item["status"])

def ambilArsip(daftar):
    hasil=[]
    for item in daftar:
        if item["status"] == statusSelesai:
            hasil.append(item)
    return hasil

def cariLaporan(daftar, kata):
    hasil=[]
    kata= kata.lower()
    for item in daftar:
        if(kata in item["judul"].lower()
                or kata in item["lokasi"].lower()
                or kata in item["deskripsi"].lower()):
            hasil.append(item)
    return hasil

def tampilkanRiwayat(daftar, lihatSemua):
    if len(daftar) == 0:
        print("\nBelum ada laporan yang pernah dibuat.")
        return

    if lihatSemua:
        print(f"\n{'ID':<8} | {'Pelapor':<12} | {'Judul Laporan':<20} | {'Lokasi':<18} | {'Tanggal':<16} | {'Status':<22}")
        for item in daftar:
            print(f"{item['id']:<8} | {item['pelapor']:<12} | {item['judul']:<20} | {item['lokasi']:<18} | {item['tanggal']:<16} | {item['status']:<22}")
    else:
        print(f"\n{'ID':<8} | {'Judul Laporan':<20} | {'Lokasi':<18} | {'Tanggal':<16} | {'Status':<22}")
        for item in daftar:
            print(f"{item['id']:<8} | {item['judul']:<20} | {item['lokasi']:<18} | {item['tanggal']:<16} | {item['status']:<22}")
    print(f"\nTotal: {len(daftar)} laporan")

def menuArsip(namaPelapor, lihatSemua=False):
    while True:
        # daftar laporan diambil ulang tiap loop supaya selalu yang terbaru
        daftarSaya = ambilLaporanSaya(namaPelapor, lihatSemua)

        print("\n=== ARSIP DAN RIWAYAT ===")
        print("1. Lihat arsip (laporan selesai)")
        print("2. Cari laporan")
        print("3. Riwayat semua laporan" if lihatSemua else "3. Riwayat laporan saya")
        print("0. Kembali")
        pilihan = input("\nPilih menu:")

        if pilihan == "1":
            tampilkanLaporan(ambilArsip(daftarSaya))
        elif pilihan == "2":
            kata = input("\nCari berdasarkan judul, lokasi, atau deskripsi:")
            tampilkanLaporan(cariLaporan(daftarSaya, kata))
        elif pilihan == "3":
            tampilkanRiwayat(daftarSaya, lihatSemua)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")