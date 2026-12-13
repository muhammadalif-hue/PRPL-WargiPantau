from fitur.buatLaporan import dataLaporan

# batas anggaran: di atas batas ini RW bisa acc, minta revisi RAB, atau tolak
# sampai batas ini RW cuma bisa acc atau tolak (anggarannya masih rendah)
batasDanaRw = 1000000

# status pengajuan dana (dipakai juga di persetujuanAnggaran.py)
danaMenunggu = "Menunggu Persetujuan RW"
danaDisetujui = "Disetujui RW"
danaDitolak = "Ditolak RW"
danaRevisi = "Perlu Revisi RAB"

def formatRupiah(angka):
    return "Rp " + f"{angka:,}".replace(",", ".")

def verifikasiEskalasi():
    print("\n[PENGAJUAN ANGGARAN KE RW]")
    
    if not dataLaporan:
        print("\nBelum ada laporan masuk.")
        return
    
    for x in dataLaporan:
        baris = f"[{x['id']}] {x['judul']} | Status: {x['status']}"
        if "anggaran" in x:
            baris += f" | Anggaran: {formatRupiah(x['anggaran'])} ({x['status_dana']})"
        if x.get('status_dana') == danaRevisi:
            baris += f" | Catatan RW: {x['catatan_revisi']}"
        print(baris)
        
    idTarget = input("\nMasukkan ID Laporan yang ingin diajukan anggarannya: ").strip()
    target = next((x for x in dataLaporan if x['id'].lower() == idTarget.lower()), None)
    
    if not target:
        print("\n[ERROR] Laporan dengan ID tersebut tidak ditemukan.")
        return
    
    # masih menunggu / sudah disetujui = gak perlu diajukan lagi
    # (kalau ditolak atau diminta revisi RAB, boleh diajukan ulang)
    if target.get('status_dana') in (danaMenunggu, danaDisetujui):
        print(f"\n[INFO] Pengajuan laporan ini sudah ada: {formatRupiah(target['anggaran'])} ({target['status_dana']}).")
        return
    
    print(f"\nMemproses Laporan: [{target['id']}] {target['judul']}")
    
    try:
        anggaran = int(input("Masukkan anggaran yang dibutuhkan (Rp, angka saja): "))
    except ValueError:
        print("\n[ERROR] Input harus berupa angka (tanpa titik/koma).")
        return
    
    if anggaran <= 0:
        print("\n[ERROR] Anggaran harus lebih dari 0.")
        return
    
    if anggaran > batasDanaRw:
        print(f"\n[INFO] Anggaran {formatRupiah(anggaran)} melebihi {formatRupiah(batasDanaRw)}, RW bisa menyetujui, meminta revisi RAB, atau menolak.")
    else:
        print(f"\n[INFO] Anggaran {formatRupiah(anggaran)} tidak melebihi {formatRupiah(batasDanaRw)}, RW bisa menyetujui atau menolak.")
    
    target['anggaran'] = anggaran
    target['status_dana'] = danaMenunggu
    target.pop('catatan_revisi', None)  # catatan revisi lama dihapus kalau diajukan ulang
    print(f"\n[SUKSES] Pengajuan anggaran laporan {target['id']} berhasil dikirim ke RW.")