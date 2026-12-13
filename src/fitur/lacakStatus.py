from fitur.verifikasiEskalasi import ambilPengajuanLaporan, formatRupiah

def lacakStatus(namaPelapor, dataLaporan, lihatSemua=False):
    # lihatSemua=True  -> dipakai admin/superadmin, tampil laporan semua pelapor
    # lihatSemua=False -> dipakai pelapor, hanya laporan miliknya sendiri
    if lihatSemua:
        laporanTampil = list(dataLaporan)
        judulMenu = "Daftar Semua Laporan Warga:"
        pesanKosong = "Belum ada laporan yang masuk."
    else:
        laporanTampil = [x for x in dataLaporan if x['pelapor'] == namaPelapor]
        judulMenu = "Daftar Laporan Anda:"
        pesanKosong = "Anda belum mengirimkan laporan apapun."

    print(f"\n{judulMenu}")

    if not laporanTampil:
        print(f"\n{pesanKosong}")
        return

    # tabel ringkasan (admin/superadmin dapat kolom Pelapor tambahan)
    if lihatSemua:
        print(f"{'ID':<8} | {'Pelapor':<12} | {'Judul Laporan':<20} | {'Tanggal':<16} | {'Status':<22}")
        for laporan in laporanTampil:
            print(f"{laporan['id']:<8} | {laporan['pelapor']:<12} | {laporan['judul']:<20} | {laporan['tanggal']:<16} | {laporan['status']:<22}")
    else:
        print(f"{'ID':<8} | {'Judul Laporan':<20} | {'Tanggal':<16} | {'Status':<22}")
        for laporan in laporanTampil:
            print(f"{laporan['id']:<8} | {laporan['judul']:<20} | {laporan['tanggal']:<16} | {laporan['status']:<22}")

    idCari = input("\nMasukkan ID Laporan untuk detail lengkap (atau tekan Enter untuk kembali): ").strip()
    if idCari:
        detail = next((x for x in laporanTampil if x['id'].lower() == idCari.lower()), None)
        if detail:
            print("\nDETAIL LAPORAN")
            print(f"\nID Laporan : {detail['id']}")
            print(f"Pelapor    : {detail['pelapor']}")
            print(f"Tanggal    : {detail['tanggal']}")
            print(f"Judul      : {detail['judul']}")
            print(f"Lokasi     : {detail['lokasi']}")
            print(f"Deskripsi  : {detail['deskripsi']}")
            print(f"Foto       : {detail['foto']}")
            print(f"STATUS     : [{detail['status']}]")

            # riwayat pengajuan anggaran laporan ini (bisa lebih dari satu)
            daftarPengajuan = ambilPengajuanLaporan(detail['id'])
            if daftarPengajuan:
                print("\nRIWAYAT PENGAJUAN ANGGARAN")
                print(f"{'ID':<7} | {'Tanggal Pengajuan':<17} | {'Anggaran':<14} | {'Status':<22}")
                for p in daftarPengajuan:
                    print(f"{p['idPengajuan']:<7} | {p['tanggalPengajuan']:<17} | {formatRupiah(p['anggaran']):<14} | {p['status_dana']:<22}")
                    if p['catatan_revisi']:
                        print(f"          Catatan RW: {p['catatan_revisi']}")
        else:
            print("\n[ERROR] ID Laporan tidak ketemu")