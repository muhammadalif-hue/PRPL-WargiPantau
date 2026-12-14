# func buat nambah pengguna + aktivasi akun (khusus Superadmin)
# Data warga per KK berasal dari website pendataan penduduk yang dikelola terpisah.
# Superadmin memasukkannya ke sini untuk membuat akun Pelapor + nomor WhatsApp (notifikasi).
# Akun baru berstatus Nonaktif sampai Superadmin mengaktifkannya lewat kelolaStatusAkun().

from fitur.login import bacaCsv, tulisCsv, enkripsiSandi, berkasPengguna, kolomPengguna

# nilai ini harus sama persis dengan yang dicek di login.py ("Aktif")
statusAktif = "Aktif"
statusNonaktif = "Nonaktif"


# cek nik / no kk cuy (16 digit angka)
def nikValid(nik):
    return nik.isdigit() and len(nik) == 16


def nomorWaValid(nomor):
    # format Indonesia: 08xxxxxxxxxx (10-13 digit)
    return nomor.isdigit() and nomor.startswith("08") and 10 <= len(nomor) <= 13


def tambahSatuWarga(daftarPengguna):
    """Minta data satu anggota KK. Return dict pengguna baru, atau None kalau ada input yang salah."""
    nik = input("Masukkan NIK (16 digit): ").strip()
    if not nikValid(nik):
        print("[ERROR] NIK tidak valid. Pastikan 16 digit angka.")
        return None
    if any(p["nik"] == nik for p in daftarPengguna):
        print("[ERROR] NIK sudah terdaftar. Silakan gunakan NIK lain.")
        return None

    namaLengkap = input("Masukkan Nama Lengkap: ").strip()
    if not namaLengkap:
        print("[ERROR] Nama Lengkap tidak boleh kosong.")
        return None

    wilayah = input("Masukkan Wilayah (misal: Kecamatan/Kelurahan): ").strip()
    if not wilayah:
        print("[ERROR] Wilayah tidak boleh kosong.")
        return None

    nomorWa = input("Masukkan Nomor WhatsApp (misal: 081234567890): ").strip()
    if not nomorWaValid(nomorWa):
        print("[ERROR] Nomor WhatsApp tidak valid. Pastikan diawali '08' dan panjangnya 10-13 digit.")
        return None

    namaPengguna = input("Masukkan Nama Pengguna (username): ").strip()
    if not namaPengguna:
        print("[ERROR] Nama Pengguna tidak boleh kosong.")
        return None
    # nama_pengguna dipakai buat login dan jadi kunci laporan, jadi harus unik
    if any(p["nama_pengguna"] == namaPengguna for p in daftarPengguna):
        print("[ERROR] Nama Pengguna sudah dipakai. Silakan gunakan yang lain.")
        return None

    sandi = input("Masukkan Sandi (password, min. 6 karakter): ").strip()
    if len(sandi) < 6:
        print("[ERROR] Sandi minimal 6 karakter.")
        return None

    idBaru = max((int(p["id_pengguna"]) for p in daftarPengguna), default=0) + 1
    return {
        "id_pengguna": str(idBaru),
        "nik": nik,
        "nama_lengkap": namaLengkap,
        "nama_pengguna": namaPengguna,
        "kata_sandi": enkripsiSandi(sandi),
        "peran": "Pelapor",
        "wilayah": wilayah,
        "hak_akses": "",
        "nomor_whatsapp": nomorWa,
        "status_akun": statusNonaktif,  # harus diaktifkan Superadmin dulu
    }


# nambahin pengguna (1 KK, bisa banyak anggota)
def tambahPengguna():
    print("\n[SUPERADMIN] Tambah Pengguna (Data Warga per KK)")
    daftarPengguna = bacaCsv(berkasPengguna)

    noKK = input("No KK (16 digit): ").strip()
    if not nikValid(noKK):
        print("[ERROR] No KK tidak valid. Pastikan 16 digit angka.")
        return

    jumlahDitambah = 0
    while True:
        print(f"\nAnggota KK {noKK} (ke-{jumlahDitambah + 1})")
        warga = tambahSatuWarga(daftarPengguna)

        if warga:
            daftarPengguna.append(warga)
            jumlahDitambah += 1
            print(f"[SUKSES] Akun pelapor untuk {warga['nama_lengkap']} dibuat "
                  f"(WhatsApp notifikasi: {warga['nomor_whatsapp']}), status: {warga['status_akun']}")

        lagi = input("Tambah anggota KK lain? (y/n): ").strip().lower()
        if lagi != "y":
            break

    if jumlahDitambah > 0:
        tulisCsv(berkasPengguna, kolomPengguna, daftarPengguna)
        print(f"\n[INFO] Total {jumlahDitambah} akun pelapor berhasil ditambahkan untuk KK {noKK}.")
        print("[INFO] Akun baru masih Nonaktif. Aktifkan lewat menu 'Kelola Status Akun' supaya warga bisa login.")
    else:
        print("\n[INFO] Tidak ada akun pelapor yang ditambahkan.")


# aktivasi / nonaktifkan akun
def kelolaStatusAkun():
    print("\n[SUPERADMIN] Aktifkan / Nonaktifkan Akun")

    while True:
        # dibaca ulang tiap loop supaya tabel selalu yang terbaru
        daftarPengguna = bacaCsv(berkasPengguna)

        print(f"\n{'ID':<4} | {'Nama Pengguna':<15} | {'Nama Lengkap':<26} | {'Peran':<16} | Status")
        for p in daftarPengguna:
            print(f"{p['id_pengguna']:<4} | {p['nama_pengguna']:<15} | {p['nama_lengkap']:<26} | {p['peran']:<16} | {p['status_akun']}")

        idTarget = input("\nMasukkan ID pengguna (Enter untuk kembali): ").strip()
        if not idTarget:
            return

        target = next((p for p in daftarPengguna if p["id_pengguna"] == idTarget), None)
        if not target:
            print("\n[ERROR] ID pengguna tidak ditemukan.")
            continue

        if target["peran"] == "Superadmin":
            print("\n[ERROR] Akun Superadmin tidak bisa diubah statusnya.")
            continue

        # Aktif -> Nonaktif, selain itu (Nonaktif / nilai lain) -> Aktif
        if target["status_akun"] == statusAktif:
            target["status_akun"] = statusNonaktif
        else:
            target["status_akun"] = statusAktif

        tulisCsv(berkasPengguna, kolomPengguna, daftarPengguna)
        print(f"\n[SUKSES] Status akun {target['nama_pengguna']} sekarang: {target['status_akun']}")
