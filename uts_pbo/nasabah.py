class Nasabah:
    """Superclass: data umum seorang nasabah asuransi."""

    def __init__(self, id_nasabah, nama, umur, alamat):
        self.__id_nasabah = id_nasabah
        self.__nama = nama
        self.__umur = umur
        self.__alamat = alamat

    def get_id(self):
        return self.__id_nasabah

    def get_nama(self):
        return self.__nama

    def get_umur(self):
        return self.__umur

    def get_alamat(self):
        return self.__alamat

    def set_nama(self, nama):
        if nama.strip():
            self.__nama = nama.strip()

    def set_umur(self, umur):
        if umur > 0:
            self.__umur = umur

    def set_alamat(self, alamat):
        if alamat.strip():
            self.__alamat = alamat.strip()

    def jenis_nasabah(self):
        """Dioverride oleh subclass."""
        return "Umum"

    def hitung_premi(self):
        """Premi dasar per bulan. Dioverride oleh subclass."""
        return 100000

    def info(self):
        """Mengembalikan ringkasan data nasabah dalam bentuk teks."""
        return (f"ID     : {self.__id_nasabah}\n"
                f"Nama   : {self.__nama}\n"
                f"Umur   : {self.__umur} tahun\n"
                f"Alamat : {self.__alamat}\n"
                f"Jenis  : {self.jenis_nasabah()}")


class NasabahKesehatan(Nasabah):
    """Subclass 1: nasabah asuransi kesehatan (extends Nasabah)."""

    def __init__(self, id_nasabah, nama, umur, alamat, riwayat_penyakit, kelas_rawat):
        # Memanggil constructor superclass
        super().__init__(id_nasabah, nama, umur, alamat)
        self.__riwayat_penyakit = riwayat_penyakit
        self.__kelas_rawat = kelas_rawat  # 1, 2, atau 3

    def get_riwayat_penyakit(self):
        return self.__riwayat_penyakit

    def get_kelas_rawat(self):
        return self.__kelas_rawat

    def set_riwayat_penyakit(self, riwayat):
        self.__riwayat_penyakit = riwayat

    def set_kelas_rawat(self, kelas):
        if kelas in (1, 2, 3):
            self.__kelas_rawat = kelas

    # Method override (polymorphism)
    def jenis_nasabah(self):
        return "Asuransi Kesehatan"

    def hitung_premi(self):
        tarif = {1: 300000, 2: 200000, 3: 120000}
        premi = tarif[self.__kelas_rawat]
        if self.__riwayat_penyakit.lower() not in ("", "tidak ada", "-"):
            premi += 50000
        return premi

    def info(self):
        return (super().info() + f"\nRiwayat penyakit : {self.__riwayat_penyakit}"
                f"\nKelas rawat      : {self.__kelas_rawat}")


class NasabahJiwa(Nasabah):
    """Subclass 2: nasabah asuransi jiwa (extends Nasabah)."""

    def __init__(self, id_nasabah, nama, umur, alamat, uang_pertanggungan, penerima_manfaat):
        super().__init__(id_nasabah, nama, umur, alamat)
        self.__uang_pertanggungan = uang_pertanggungan
        self.__penerima_manfaat = penerima_manfaat

    def get_uang_pertanggungan(self):
        return self.__uang_pertanggungan

    def get_penerima_manfaat(self):
        return self.__penerima_manfaat

    def set_uang_pertanggungan(self, nilai):
        if nilai > 0:
            self.__uang_pertanggungan = nilai

    def set_penerima_manfaat(self, nama):
        if nama.strip():
            self.__penerima_manfaat = nama.strip()

    def jenis_nasabah(self):
        return "Asuransi Jiwa"

    def hitung_premi(self):
        premi = self.__uang_pertanggungan * 0.005
        if self.get_umur() > 40:
            premi *= 1.25
        return int(premi)

    def info(self):
        return (super().info() + f"\nUang pertanggungan : Rp{self.__uang_pertanggungan:,}"
                f"\nPenerima manfaat   : {self.__penerima_manfaat}")