from nasabah import NasabahKesehatan, NasabahJiwa
from polis import Polis

daftar_polis = []
counter = {"nasabah": 0, "polis": 0}


def input_angka(pesan, valid=None):
    """Meminta input angka sampai valid."""
    while True:
        try:
            nilai = int(input(pesan))
            if valid is None or nilai in valid:
                return nilai
            print("  Pilihan tidak tersedia.")
        except ValueError:
            print("  Masukkan angka yang benar!")


def cari_polis(no_polis):
    for p in daftar_polis:
        if p.get_no_polis().lower() == no_polis.lower():
            return p
    return None


def tambah_data():
    print("\n--- TAMBAH DATA ---")
    print("1. Nasabah Asuransi Kesehatan")
    print("2. Nasabah Asuransi Jiwa")
    jenis = input_angka("Pilih jenis: ", (1, 2))

    counter["nasabah"] += 1
    counter["polis"] += 1
    id_n = f"N{counter['nasabah']:03d}"
    no_p = f"P{counter['polis']:03d}"

    nama = input("Nama   : ")
    umur = input_angka("Umur   : ")
    alamat = input("Alamat : ")

    if jenis == 1:
        riwayat = input("Riwayat penyakit (isi 'tidak ada' jika tidak): ")
        kelas = input_angka("Kelas rawat (1/2/3): ", (1, 2, 3))
        nasabah = NasabahKesehatan(id_n, nama, umur, alamat, riwayat, kelas)
    else:
        uang = input_angka("Uang pertanggungan (Rp): ")
        penerima = input("Penerima manfaat: ")
        nasabah = NasabahJiwa(id_n, nama, umur, alamat, uang, penerima)

    daftar_polis.append(Polis(no_p, nasabah))
    print(f"Data berhasil ditambahkan. No. Polis: {no_p}")


def tampilkan_data():
    print("\n--- DAFTAR POLIS & NASABAH ---")
    if not daftar_polis:
        print("Belum ada data.")
        return
    for p in daftar_polis:
        print("=" * 40)
        print(p.info())
    print("=" * 40)


def cari_data():
    print("\n--- CARI DATA ---")
    kata = input("Masukkan nama nasabah / no. polis: ").lower()
    hasil = [p for p in daftar_polis
             if kata in p.get_nasabah().get_nama().lower()
             or kata == p.get_no_polis().lower()]
    if not hasil:
        print("Data tidak ditemukan.")
    for p in hasil:
        print("=" * 40)
        print(p.info())


def ubah_data():
    print("\n--- UBAH DATA ---")
    p = cari_polis(input("No. polis yang diubah: "))
    if p is None:
        print("Polis tidak ditemukan.")
        return
    n = p.get_nasabah()
    print("1. Nama\n2. Umur\n3. Alamat")
    pilih = input_angka("Data yang diubah: ", (1, 2, 3))
    if pilih == 1:
        n.set_nama(input("Nama baru: "))
    elif pilih == 2:
        n.set_umur(input_angka("Umur baru: "))
    else:
        n.set_alamat(input("Alamat baru: "))
    print("Data berhasil diubah.")


def cek_status():
    print("\n--- CEK STATUS POLIS ---")
    p = cari_polis(input("No. polis: "))
    if p is None:
        print("Polis tidak ditemukan.")
        return
    print(p.cek_status())
    if input_angka("Ubah status? (1=Ya, 0=Tidak): ", (0, 1)) == 1:
        if p.get_status() == "Aktif":
            p.nonaktifkan()
        else:
            p.aktifkan()
        print(p.cek_status())


def main():
    while True:
        print("\n===== APLIKASI ASURANSI NASABAH =====")
        print("1. Tambah data")
        print("2. Tampilkan data")
        print("3. Cari data")
        print("4. Ubah data")
        print("5. Cek status data")
        print("6. Keluar dari program")
        pilih = input_angka("Pilih menu (1-6): ", range(1, 7))
        if pilih == 1:
            tambah_data()
        elif pilih == 2:
            tampilkan_data()
        elif pilih == 3:
            cari_data()
        elif pilih == 4:
            ubah_data()
        elif pilih == 5:
            cek_status()
        else:
            print("Terima kasih. Program selesai.")
            break


if __name__ == "__main__":
    main()
