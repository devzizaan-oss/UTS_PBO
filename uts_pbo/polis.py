from datetime import date


class Polis:
    def __init__(self, no_polis, nasabah, tanggal_mulai=None):
        self.__no_polis = no_polis
        self.__nasabah = nasabah          # objek Nasabah (association)
        self.__tanggal_mulai = tanggal_mulai or date.today()
        self.__status = "Aktif"

    def get_no_polis(self):
        return self.__no_polis

    def get_nasabah(self):
        return self.__nasabah

    def get_tanggal_mulai(self):
        return self.__tanggal_mulai

    def get_status(self):
        return self.__status

    def aktifkan(self):
        self.__status = "Aktif"

    def nonaktifkan(self):
        self.__status = "Tidak Aktif"

    def cek_status(self):
        return (f"Polis {self.__no_polis} milik {self.__nasabah.get_nama()} "
                f"berstatus: {self.__status}")

    def info(self):
        return (f"No. Polis     : {self.__no_polis}\n"
                f"Tgl mulai     : {self.__tanggal_mulai}\n"
                f"Status        : {self.__status}\n"
                f"Premi / bulan : Rp{self.__nasabah.hitung_premi():,}\n"
                f"--- Data Pemilik ---\n{self.__nasabah.info()}")