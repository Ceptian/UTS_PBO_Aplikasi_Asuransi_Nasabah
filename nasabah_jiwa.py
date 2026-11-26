# SUBCLASS: NASABAH JIWA

# Mengambil class Nasabah dari file nasabah.py
from nasabah import Nasabah

class NasabahJiwa(Nasabah):

    # Constructor untuk data nasabah jiwa
    def __init__(self, id_nasabah, nama, no_hp,
                 ahli_waris, uang_pertanggungan):

        # Memanggil constructor dari superclass
        super().__init__(id_nasabah, nama, no_hp)

        # Atribut private khusus nasabah jiwa
        self.__ahli_waris = ahli_waris
        self.__uang_pertanggungan = uang_pertanggungan

    # Getter untuk mengambil nama ahli waris
    def get_ahli_waris(self):
        return self.__ahli_waris

    # Getter untuk mengambil uang pertanggungan
    def get_uang_pertanggungan(self):
        return self.__uang_pertanggungan

    # Method untuk menampilkan manfaat asuransi jiwa
    def tampilkan_manfaat(self):
        print("Ahli Waris         :", self.__ahli_waris)
        print("Uang Pertanggungan : Rp", self.__uang_pertanggungan)

    # Method untuk mengubah uang pertanggungan
    def ubah_uang_pertanggungan(self, jumlah_baru):
        self.__uang_pertanggungan = jumlah_baru
