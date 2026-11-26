# SUPERCLASS: NASABAH

class Nasabah:

    # Constructor untuk mengisi data awal nasabah
    def __init__(self, id_nasabah, nama, no_hp):

        # Atribut private
        self.__id_nasabah = id_nasabah
        self.__nama = nama
        self.__no_hp = no_hp
        self.__status = "Aktif"

    # Getter untuk mengambil ID nasabah
    def get_id(self):
        return self.__id_nasabah

    # Getter untuk mengambil nama nasabah
    def get_nama(self):
        return self.__nama

    # Getter untuk mengambil nomor HP
    def get_no_hp(self):
        return self.__no_hp

    # Getter untuk mengambil status
    def get_status(self):
        return self.__status

    # Method untuk mengubah data nasabah
    def ubah_data(self, nama, no_hp):
        self.__nama = nama
        self.__no_hp = no_hp

    # Method untuk mengecek status nasabah
    def cek_status(self):
        return self.__status

    # Method untuk menampilkan informasi nasabah
    def tampilkan_info(self):
        print("ID Nasabah :", self.__id_nasabah)
        print("Nama       :", self.__nama)
        print("No HP      :", self.__no_hp)
        print("Status     :", self.__status)
