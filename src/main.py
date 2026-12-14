##NOTEESSSSSSS! 
# ini jadi file utama, nanti di run nya dari sini
# kalo misalnya mau bikin fitur, dibikin function baru di file baru, terus di import ke main.py, biar rapih ajaa hehee

from fitur.login import siapkanDataLogin, login
from fitur.buatLaporan import buatLaporan, dataLaporan
from fitur.lacakStatus import lacakStatus
from fitur.adminAkses import adminAkses
from fitur.verifikasiEskalasi import verifikasiEskalasi
from fitur.persetujuanAnggaran import persetujuanAnggaran
from fitur.arsip import menuArsip
from fitur.tambahPengguna import tambahPengguna, kelolaStatusAkun

def menuUtama(pengguna):
    # wargaAktif sekarang diambil dari hasil login (bukan "asep" lagi)
    # pakai nama_pengguna karena unik, jadi lacakStatus gak ketuker antar warga
    wargaAktif = pengguna["nama_pengguna"]
    
    # pembagian hak akses sesuai peran: Pelapor, Admin/Pengelola, dan Superadmin
    adalahPelapor = pengguna["peran"] == "Pelapor"
    adalahSuperadmin = pengguna["peran"] == "Superadmin"
    
    while True:
        print("\nWargiPantau 0.1")
        print(f"Login sebagai: {pengguna['nama_lengkap']} ({pengguna['peran']})")
        
        # menu buat pelapor
        if adalahPelapor:
            print("1. Buat Laporan Baru")
            print("2. Lacak Status Laporan Saya")
            print("3. Arsip dan Riwayat")
            print("4. Logout")
            
            pilihanMenu = input("Pilih menu (1-4): ")
            
            if pilihanMenu == "1":
                buatLaporan(wargaAktif)
            elif pilihanMenu == "2":
                # pelapor cuma bisa lihat laporan miliknya sendiri
                lacakStatus(wargaAktif, dataLaporan)
            elif pilihanMenu == "3":
                menuArsip()
            elif pilihanMenu == "4":
                print("\nAnda telah logout.")
                break
            else:
                print("\nPilihan tidak valid. Silakan coba lagi.")
        
        # menu buat superadmin (RW): gak bisa update/verifikasi, cuma persetujuan anggaran
        elif adalahSuperadmin:
            print("1. Lacak Status Laporan")
            print("2. Persetujuan Anggaran")
            print("3. Arsip dan Riwayat")
            if adalahSuperadmin:
                print("4. Tambah Pengguna (Data KK)")
                print("5. Kelola Status Akun")
                print("6. Logout")
                batas = "6"
            else:
                print("5. Logout")
                batas = "5"

            pilihanMenu = input("Pilih menu (1-{batas}): ").strip()

            if pilihanMenu == "1":
                # superadmin bisa lihat semua laporan dari seluruh pelapor
                lacakStatus(wargaAktif, dataLaporan, lihatSemua=True)
            elif pilihanMenu == "2":
                persetujuanAnggaran()
            elif pilihanMenu == "3":
                menuArsip()
            elif adalahSuperadmin and pilihanMenu == "4":
                tambahPengguna()
            elif adalahSuperadmin and pilihanMenu == "5":
                kelolaStatusAkun()
            elif pilihanMenu == batas:
                print("\nAnda telah logout.")
                break
            else:
                print("\nPilihan tidak valid. Silakan coba lagi.")
        
        # menu buat admin/pengelola
        else:
            print("1. Lacak Status Laporan")
            print("2. Update Status Laporan")
            print("3. Verifikasi dan Eskalasi Laporan")
            print("4. Arsip dan Riwayat")
            print("5. Logout")

            pilihanMenu = input("Pilih menu (1-5): ").strip()

            if pilihanMenu == "1":
                # admin bisa lihat semua laporan dari seluruh pelapor
                lacakStatus(wargaAktif, dataLaporan, lihatSemua=True)
            elif pilihanMenu == "2":
                adminAkses()
            elif pilihanMenu == "3":
                verifikasiEskalasi()
            elif pilihanMenu == "4":
                menuArsip()
            elif pilihanMenu == "5":
                print("\nAnda telah logout.")
                break
            else:
                print("\nPilihan tidak valid. Silakan coba lagi.")
            
def main():
    siapkanDataLogin()
    
    while True:
        print("\nWargiPantau 0.1")
        print("1. Login")
        print("0. Keluar")
        
        pilihanAwal = input("Pilih menu (0-1): ")
        
        if pilihanAwal == '1':
            pengguna = login()
            if pengguna:
                menuUtama(pengguna)
        elif pilihanAwal == '0':
            print("\nTerima kasih telah menggunakan WargiPantau. Hatur nuhun sadayanaa!")
            break
        else:
            print("\nPilihan tidak valid. Silakan coba lagi.")
            
if __name__ == "__main__":
    main()