from fitur.buatLaporan import dataLaporan
from fitur.verifikasiEskalasi import batasDanaRw, formatRupiah, danaMenunggu, danaDisetujui, danaDitolak, danaRevisi

def persetujuanAnggaran():
    print("\n[SUPERADMIN] PERSETUJUAN PENGAJUAN ANGGARAN")
    
    daftarMenunggu = [x for x in dataLaporan if x.get('status_dana') == danaMenunggu]
    
    if not daftarMenunggu:
        print("\nTidak ada pengajuan anggaran yang menunggu persetujuan.")
        return
    
    for x in daftarMenunggu:
        if x['anggaran'] > batasDanaRw:
            keterangan = "bisa acc / revisi RAB / tolak"
        else:
            keterangan = "bisa acc / tolak"
        print(f"[{x['id']}] {x['judul']} | Anggaran: {formatRupiah(x['anggaran'])} | {keterangan}")
    
    idTarget = input("\nMasukkan ID Laporan yang ingin diproses: ").strip()
    target = next((x for x in daftarMenunggu if x['id'].lower() == idTarget.lower()), None)
    
    if not target:
        print("\n[ERROR] Pengajuan dengan ID tersebut tidak ditemukan.")
        return
    
    print(f"\nMemproses Pengajuan: [{target['id']}] {target['judul']}")
    print(f"Anggaran: {formatRupiah(target['anggaran'])}")
    
    # di atas batas: acc / revisi RAB / tolak
    if target['anggaran'] > batasDanaRw:
        print("1. Setujui (ACC)")
        print("2. Minta Revisi RAB")
        print("3. Tolak")
        pilihan = input("Pilih keputusan (1/2/3): ").strip()
        keputusan = {"1": "setuju", "2": "revisi", "3": "tolak"}.get(pilihan)
    # sampai batas: acc / tolak aja
    else:
        print("1. Setujui (ACC)")
        print("2. Tolak (anggaran masih rendah)")
        pilihan = input("Pilih keputusan (1/2): ").strip()
        keputusan = {"1": "setuju", "2": "tolak"}.get(pilihan)
    
    if keputusan == "setuju":
        target['status_dana'] = danaDisetujui
        print(f"\n[SUKSES] Pengajuan anggaran {target['id']} disetujui.")
    elif keputusan == "revisi":
        catatan = input("Masukkan catatan revisi RAB: ").strip()
        if not catatan:
            print("\n[ERROR] Catatan revisi tidak boleh kosong.")
            return
        target['status_dana'] = danaRevisi
        target['catatan_revisi'] = catatan
        print(f"\n[SUKSES] Pengajuan anggaran {target['id']} dikembalikan ke admin untuk revisi RAB.")
    elif keputusan == "tolak":
        target['status_dana'] = danaDitolak
        print(f"\n[SUKSES] Pengajuan anggaran {target['id']} ditolak.")
    else:
        print("\n[ERROR] Pilihan tidak valid.")