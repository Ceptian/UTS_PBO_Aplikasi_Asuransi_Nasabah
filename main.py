# PROGRAM UTAMA APLIKASI ASURANSI NASABAH

# Menghubungkan semua class dari file lain
from nasabah_kesehatan import NasabahKesehatan
from nasabah_jiwa import NasabahJiwa
from polis import Polis

# List untuk menyimpan data nasabah dan polis
daftar_nasabah = []
daftar_polis = []

# FUNGSI MENCARI NASABAH
def cari_nasabah(id_nasabah):
    for nasabah in daftar_nasabah:
        if nasabah.get_id() == id_nasabah:
            return nasabah
    return None

# FUNGSI MENCARI POLIS
def cari_polis(nomor_polis):
    for polis in daftar_polis:
        if polis.get_nomor_polis() == nomor_polis:
            return polis
    return None

# MENU 1: TAMBAH DATA
def tambah_data():
    print("\n=== TAMBAH DATA ===")
    print("1. Tambah Nasabah Kesehatan")
    print("2. Tambah Nasabah Jiwa")
    print("3. Tambah Polis")
    pilihan = input("Pilih jenis data: ")

    # Menambahkan nasabah kesehatan
    if pilihan == "1":
        id_nasabah = input("ID Nasabah: ")
        if cari_nasabah(id_nasabah):
            print("ID nasabah sudah digunakan!")
            return

        nama = input("Nama Nasabah: ")
        no_hp = input("Nomor HP: ")
        jenis = input("Jenis Perawatan: ")
        try:
            batas = int(input("Batas Klaim: Rp "))
            if batas <= 0:
                print("Batas klaim harus lebih dari 0!")
                return
        except ValueError:
            print("Masukkan angka yang benar!")
            return

        nasabah = NasabahKesehatan(id_nasabah, nama, no_hp, jenis, batas)
        daftar_nasabah.append(nasabah)
        print("Nasabah kesehatan berhasil ditambahkan!")

    # Menambahkan nasabah jiwa
    elif pilihan == "2":
        id_nasabah = input("ID Nasabah: ")
        if cari_nasabah(id_nasabah):
            print("ID nasabah sudah digunakan!")
            return

        nama = input("Nama Nasabah: ")
        no_hp = input("Nomor HP: ")
        ahli_waris = input("Nama Ahli Waris: ")
        try:
            uang = int(input("Uang Pertanggungan: Rp "))
            if uang <= 0:
                print("Uang pertanggungan harus lebih dari 0!")
                return
        except ValueError:
            print("Masukkan angka yang benar!")
            return

        nasabah = NasabahJiwa(id_nasabah, nama, no_hp, ahli_waris, uang)
        daftar_nasabah.append(nasabah)
        print("Nasabah jiwa berhasil ditambahkan!")

    # Menambahkan polis
    elif pilihan == "3":
        nomor = input("Nomor Polis: ")
        if cari_polis(nomor):
            print("Nomor polis sudah digunakan!")
            return

        id_nasabah = input("ID Nasabah pemilik polis: ")
        nasabah = cari_nasabah(id_nasabah)
        if nasabah is None:
            print("Nasabah tidak ditemukan!")
            return

        nama_polis = input("Nama Polis: ")
        try:
            premi = int(input("Premi Bulanan: Rp "))
            if premi <= 0:
                print("Premi harus lebih dari 0!")
                return
        except ValueError:
            print("Masukkan angka yang benar!")
            return

        polis = Polis(nomor, nama_polis, premi, nasabah)
        daftar_polis.append(polis)
        print("Polis berhasil ditambahkan!")
    else:
        print("Pilihan tidak tersedia!")

# MENU 2: TAMPILKAN DATA
def tampilkan_data():
    print("\n=== DATA NASABAH ===")
    if not daftar_nasabah:
        print("Belum ada data nasabah.")

    for nasabah in daftar_nasabah:
        print("\n----------------------")
        if isinstance(nasabah, NasabahKesehatan):
            print("Jenis: Asuransi Kesehatan")
        else:
            print("Jenis: Asuransi Jiwa")

        nasabah.tampilkan_info()
        nasabah.tampilkan_manfaat()

    print("\n=== DATA POLIS ===")
    if not daftar_polis:
        print("Belum ada data polis.")

    for polis in daftar_polis:
        print("\n----------------------")
        polis.tampilkan_info()

# MENU 3: CARI DATA
def cari_data():
    print("\n=== CARI DATA ===")
    print("1. Cari Nasabah")
    print("2. Cari Polis")
    pilihan = input("Pilih: ")

    if pilihan == "1":
        id_nasabah = input("Masukkan ID Nasabah: ")
        nasabah = cari_nasabah(id_nasabah)
        if nasabah:
            print("\nData ditemukan!")
            nasabah.tampilkan_info()
            nasabah.tampilkan_manfaat()
        else:
            print("Nasabah tidak ditemukan!")

    elif pilihan == "2":
        nomor = input("Masukkan Nomor Polis: ")
        polis = cari_polis(nomor)
        if polis:
            print("\nPolis ditemukan!")
            polis.tampilkan_info()
        else:
            print("Polis tidak ditemukan!")
    else:
        print("Pilihan tidak tersedia!")

# MENU 4: UBAH DATA
def ubah_data():
    print("\n=== UBAH DATA ===")
    print("1. Ubah Data Nasabah")
    print("2. Ubah Premi Polis")
    pilihan = input("Pilih: ")

    # Mengubah data nasabah
    if pilihan == "1":
        id_nasabah = input("Masukkan ID Nasabah: ")
        nasabah = cari_nasabah(id_nasabah)
        if nasabah:
            nama = input("Nama Baru: ")
            no_hp = input("Nomor HP Baru: ")
            nasabah.ubah_data(nama, no_hp)
            print("Data nasabah berhasil diubah!")
        else:
            print("Nasabah tidak ditemukan!")

    # Mengubah premi polis
    elif pilihan == "2":
        nomor = input("Masukkan Nomor Polis: ")
        polis = cari_polis(nomor)
        if polis:
            try:
                premi = int(input("Premi Baru: Rp "))
                if premi <= 0:
                    print("Premi harus lebih dari 0!")
                    return
                polis.ubah_premi(premi)
                print("Premi berhasil diubah!")
            except ValueError:
                print("Masukkan angka yang benar!")
        else:
            print("Polis tidak ditemukan!")
    else:
        print("Pilihan tidak tersedia!")

# MENU 5: CEK STATUS DATA
def cek_status_data():
    print("\n=== CEK STATUS DATA ===")
    print("1. Cek Status Nasabah")
    print("2. Cek Status Polis")
    pilihan = input("Pilih: ")

    # Mengecek status nasabah
    if pilihan == "1":
        id_nasabah = input("Masukkan ID Nasabah: ")
        nasabah = cari_nasabah(id_nasabah)
        if nasabah:
            print("Nama Nasabah :", nasabah.get_nama())
            print("Status       :", nasabah.cek_status())
        else:
            print("Nasabah tidak ditemukan!")

    # Mengecek dan mengubah status polis
    elif pilihan == "2":
        nomor = input("Masukkan Nomor Polis: ")
        polis = cari_polis(nomor)
        if polis:
            print("Nomor Polis :", polis.get_nomor_polis())
            print("Status      :", polis.cek_status())
            print("\n1. Aktifkan Polis")
            print("2. Nonaktifkan Polis")
            status = input("Pilih perubahan status: ")

            if status == "1":
                polis.ubah_status("Aktif")
                print("Polis berhasil diaktifkan!")
            elif status == "2":
                polis.ubah_status("Tidak Aktif")
                print("Polis berhasil dinonaktifkan!")
            else:
                print("Status tidak diubah!")
        else:
            print("Polis tidak ditemukan!")
    else:
        print("Pilihan tidak tersedia!")

# PROGRAM UTAMA (MAIN MENU)
def main():
    while True:
        print("\n================================")
        print("     APLIKASI ASURANSI NASABAH")
        print("================================")
        print("1. Tambah Data")
        print("2. Tampilkan Data")
        print("3. Cari Data")
        print("4. Ubah Data")
        print("5. Cek Status Data")
        print("6. Keluar")
        print("================================")
        pilihan = input("Masukkan pilihan (1-6): ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampilkan_data()
        elif pilihan == "3":
            cari_data()
        elif pilihan == "4":
            ubah_data()
        elif pilihan == "5":
            cek_status_data()
        elif pilihan == "6":
            print("Terima kasih telah menggunakan aplikasi!")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi!")

# Menjalankan program utama
if __name__ == "__main__":
    main()