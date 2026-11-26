# CLASS ASSOCIATION: POLIS

class Polis:

    # Constructor untuk mengisi data polis
    def __init__(self, nomor_polis, nama_polis, premi, nasabah):

        # Atribut private
        self.__nomor_polis = nomor_polis
        self.__nama_polis = nama_polis
        self.__premi = premi
        self.__nasabah = nasabah
        self.__status = "Aktif"

    # Getter untuk mengambil nomor polis
    def get_nomor_polis(self):
        return self.__nomor_polis

    # Getter untuk mengambil nama polis
    def get_nama_polis(self):
        return self.__nama_polis

    # Getter untuk mengambil premi
    def get_premi(self):
        return self.__premi

    # Getter untuk mengambil objek nasabah
    def get_nasabah(self):
        return self.__nasabah

    # Getter untuk mengambil status polis
    def get_status(self):
        return self.__status

    # Method untuk menampilkan informasi polis
    def tampilkan_info(self):
        print("Nomor Polis :", self.__nomor_polis)
        print("Nama Polis  :", self.__nama_polis)
        print("Premi       : Rp", self.__premi)

        # Mengambil nama dari objek nasabah
        print("Nasabah     :", self.__nasabah.get_nama())
        print("Status Polis:", self.__status)

    # Method untuk mengubah premi polis
    def ubah_premi(self, premi_baru):
        self.__premi = premi_baru

    # Method untuk mengubah status polis
    def ubah_status(self, status_baru):
        self.__status = status_baru

    # Method untuk mengecek status polis
    def cek_status(self):
        return self.__status
