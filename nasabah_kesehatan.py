# SUBCLASS: NASABAH KESEHATAN

# Mengambil class Nasabah dari file nasabah.py
from nasabah import Nasabah

class NasabahKesehatan(Nasabah):

    # Constructor untuk data nasabah kesehatan
    def __init__(self, id_nasabah, nama, no_hp,
                 jenis_perawatan, batas_klaim):

        # Memanggil constructor dari superclass
        super().__init__(id_nasabah, nama, no_hp)

        # Atribut private khusus nasabah kesehatan
        self.__jenis_perawatan = jenis_perawatan
        self.__batas_klaim = batas_klaim

    # Getter untuk mengambil jenis perawatan
    def get_jenis_perawatan(self):
        return self.__jenis_perawatan

    # Getter untuk mengambil batas klaim
    def get_batas_klaim(self):
        return self.__batas_klaim

    # Method untuk menampilkan manfaat kesehatan
    def tampilkan_manfaat(self):
        print("Jenis Perawatan :", self.__jenis_perawatan)
        print("Batas Klaim     : Rp", self.__batas_klaim)

    # Method untuk mengubah batas klaim
    def ubah_batas_klaim(self, batas_baru):
        self.__batas_klaim = batas_baru
