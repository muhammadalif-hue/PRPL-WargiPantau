# func buat nambah pengguna (buat superadmin)

from fitur.login import (bacaCsv, tulisCsv, enkripsiSandi, berkasPengguna, kolomPengguna)

# cek nik cuy
def nikValid(nik):
    return nik.isdigit() and len(nik) == 16

def nomorWaValid(nomor):
    return nomor.isdigit() and nomor.startswith("08") and 10 <= len(nomor) <= 13

def tambahSatuWarga(daftarPengguna):
    nik = input("Masukkan NIK (16 digit): ").strip()
    
    if not nikValid(nik):
        print("[ERROR] NIK tidak valid. Pastikan 16 digit angka.")
        return None
    
    if any(p['nik'] == nik for p in daftarPengguna):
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
    
    sandi = input("Masukkan Sandi (password): ").strip()
    if not sandi:
        print("[ERROR] Sandi tidak boleh kosong.")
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
        "status_akun": "nonaktif"
    }
    
#nambain pengguna 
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
                  f"(Whatsapp Notifikasi: {warga['nomor_whatsapp']})")
            
        lagi = input("Tambah anggota KK lain? (y/n): ").strip().lower()
        if lagi != 'y':
            break
        
    if jumlahDitambah > 0:
        tulisCsv(berkasPengguna, kolomPengguna, daftarPengguna)
        print(f"\n[INFO] Total {jumlahDitambah} akun pelapor berhasil ditambahkan untuk KK {noKK}.")
    else:
        print("\n[INFO] Tidak ada akun pelapor yang ditambahkan.")
        
        
        
# aktivasi akun 

def kelolaStatusAkun():
    print("\n[SUPERADMIN] Aktifkan / Nonaktifkan Akun")
    daftarPengguna = bacaCsv(berkasPengguna)

    print(f"\n{'ID':<4} | {'Nama Pengguna':<15} | {'Nama Lengkap':<20} | {'Peran':<16} | Status")
    for p in daftarPengguna:
        print(f"{p['id_pengguna']:<4} | {p['nama_pengguna']:<15} | {p['nama_lengkap']:<20} | {p['peran']:<16} | {p['status_akun']}")

    idTarget = input("\nMasukkan ID pengguna (Enter untuk kembali): ").strip()
    if not idTarget:
        return

    target = next((p for p in daftarPengguna if p["id_pengguna"] == idTarget), None)
    if not target:
        print("\n[ERROR] ID pengguna tidak ditemukan.")
        return

    if target["peran"] == "Superadmin":
        print("\n[ERROR] Akun Superadmin tidak bisa diubah statusnya.")
        return

    target["status_akun"] = "Aktif" if target["status_akun"] != "Aktif" else "Nonaktif"
    tulisCsv(berkasPengguna, kolomPengguna, daftarPengguna)
    print(f"\n[SUKSES] Status akun {target['nama_pengguna']} sekarang: {target['status_akun']}")
                  