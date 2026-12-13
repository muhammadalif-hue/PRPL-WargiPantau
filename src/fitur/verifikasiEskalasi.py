import datetime
from fitur.buatLaporan import dataLaporan

# batas anggaran: di atas batas ini RW bisa acc, minta revisi RAB, atau tolak
# sampai batas ini RW cuma bisa acc atau tolak (anggarannya masih rendah)
batasDanaRw = 1000000

# status pengajuan dana (dipakai juga di persetujuanAnggaran.py)
danaMenunggu = "Menunggu Persetujuan RW"
danaDisetujui = "Disetujui RW"
danaDitolak = "Ditolak RW"
danaRevisi = "Perlu Revisi RAB"

# data pengajuan anggaran (dipakai juga di persetujuanAnggaran.py dan lacakStatus.py)
# 1 laporan boleh punya banyak pengajuan: kalau ditolak / diminta revisi RAB,
# pengajuan ulang disimpan sebagai pengajuan BARU (yang lama tetap tercatat sebagai riwayat)
dataPengajuan = []

def buatPengajuan(idLaporan, anggaran, statusAwal):
    pengajuan = {
        "idPengajuan": f"PA-{len(dataPengajuan) + 1:03d}",
        "idLaporan": idLaporan,
        "anggaran": anggaran,
        "status_dana": statusAwal,
        "catatan_revisi": "",
        "tanggalPengajuan": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")  # kapan pengajuan dikirim
    }
    dataPengajuan.append(pengajuan)
    return pengajuan

def ambilPengajuanLaporan(idLaporan):
    # semua pengajuan milik 1 laporan, urut dari yang paling lama
    return [p for p in dataPengajuan if p["idLaporan"] == idLaporan]

def pengajuanTerakhir(idLaporan):
    daftar = ambilPengajuanLaporan(idLaporan)
    return daftar[-1] if daftar else None

def formatRupiah(angka):
    return "Rp " + f"{angka:,}".replace(",", ".")

def verifikasiEskalasi():
    print("\n[PENGAJUAN ANGGARAN KE RW]")
    
    if not dataLaporan:
        print("\nBelum ada laporan masuk.")
        return
    
    for x in dataLaporan:
        baris = f"[{x['id']}] {x['judul']} | Status: {x['status']}"
        p = pengajuanTerakhir(x['id'])  # tampilkan pengajuan paling baru
        if p:
            jumlah = len(ambilPengajuanLaporan(x['id']))
            baris += f" | Anggaran: {formatRupiah(p['anggaran'])} ({p['status_dana']})"
            baris += f" | Diajukan: {p['tanggalPengajuan']} (pengajuan ke-{jumlah})"
            if p['status_dana'] == danaRevisi:
                baris += f" | Catatan RW: {p['catatan_revisi']}"
        print(baris)
        
    idTarget = input("\nMasukkan ID Laporan yang ingin diajukan anggarannya: ").strip()
    target = next((x for x in dataLaporan if x['id'].lower() == idTarget.lower()), None)
    
    if not target:
        print("\n[ERROR] Laporan dengan ID tersebut tidak ditemukan.")
        return
    
    # masih menunggu / sudah disetujui = gak perlu diajukan lagi
    # (kalau ditolak atau diminta revisi RAB, boleh diajukan ulang)
    p = pengajuanTerakhir(target['id'])
    if p and p['status_dana'] in (danaMenunggu, danaDisetujui):
        print(f"\n[INFO] Pengajuan laporan ini sudah ada: {formatRupiah(p['anggaran'])} ({p['status_dana']}), diajukan pada {p['tanggalPengajuan']}.")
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
    
    # selalu bikin pengajuan baru (pengajuan lama tidak ditimpa), tanggal tercatat otomatis
    baru = buatPengajuan(target['id'], anggaran, danaMenunggu)
    print(f"\n[SUKSES] Pengajuan anggaran {baru['idPengajuan']} untuk laporan {target['id']} berhasil dikirim ke RW pada {baru['tanggalPengajuan']}.")