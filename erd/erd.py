import main

class tempatGym:
    def __init__(self, kode_gym, nama_tempat, alamat_jalan, kelurahan, kecamatan):
        self.kode_gym = kode_gym
        self.nama_tempat = nama_tempat
        self.alamat_jalan = alamat_jalan
        self.kelurahan = kelurahan
        self.kecamatan = kecamatan

class pegawaiGym:
    def __init__(self, kode_pegawai, nama_pegawai, umur_pegawai, tempat_gym):
        self.kode_pegawai = kode_pegawai
        self.nama_pegawai = nama_pegawai
        self.umur_pegawai = umur_pegawai
        self.tempat_gym = tempat_gym
    
class pelatihGym:
    def __init__(self, kode_pelatih, nama, umur, kode_pegawai):
        self.kode_pelatih = kode_pelatih
        self.nama = nama
        self.umur = umur
        self.kode_pegawai = kode_pegawai

# dinamis bisa diubah    
class Alat:
    def __init__(self, kode_alat, nama, berat):
        self.kode_alat = kode_alat
        self.nama = nama
        self.berat = berat

# dinamis bisa diubah
class Pelanggan:
    def __init__(self, kode_pelanggan, nama, umur):
        self.kode_pelanggan = kode_pelanggan
        self.nama = nama
        self.umur = umur
        self.alat_digunakan = []
        
class membershipGym:
    def __init__(self, kode_membership, nama, paket):
        self.kode_membership = kode_membership
        self.nama = nama
        self.paket = paket

# data static/tetap
gym1 = tempatGym(111, "Stay Fit", "Jl. Dr. Sahardjo", "Sukorame", "Mojoroto")
gym2 = tempatGym(112, "West Gym", "Jl. Pemandian No. 25", "Bandar Lor", "Mojoroto")

pegawai1 = pegawaiGym(101, "Firman", 23, gym1.nama_tempat)
pegawai2 = pegawaiGym(102, "Andra", 20, gym1.nama_tempat)
pegawai3 = pegawaiGym(201, "Reyhan", 19, gym2.nama_tempat)
pegawai4 = pegawaiGym(202, "Yuli", 21, gym2.nama_tempat)

pelatih1 = pelatihGym(161, pegawai2.nama_pegawai, pegawai2.umur_pegawai, pegawai2.kode_pegawai)
pelatih2 = pelatihGym(162, pegawai4.nama_pegawai, pegawai4.umur_pegawai, pegawai4.kode_pegawai)

def tampil_gym1():
    print(f'''
Kode Tempat Gym: {gym1.kode_gym}
Nama Tempat Gym: {gym1.nama_tempat}
Alamat Jalan Tempat Gym: {gym1.alamat_jalan}
Kelurahan Tempat Gym: {gym1.kelurahan}
Kecamatan Tempat Gym: {gym1.kecamatan}\n
    ''')
    print(f'''
Daftar Pegawai:
1.
Kode Pegawai: {pegawai1.kode_pegawai}
Nama Pegawai: {pegawai1.nama_pegawai}
Umur Pegawai: {pegawai1.umur_pegawai}
Tempat Kerja Pegawai: {pegawai1.tempat_gym}
2.
Kode Pegawai: {pegawai2.kode_pegawai}
Nama Pegawai: {pegawai2.nama_pegawai}
Umur Pegawai: {pegawai2.umur_pegawai}
Tempat Kerja Pegawai: {pegawai2.tempat_gym}
Pelatih:
Kode Pelatih: {pelatih1.kode_pelatih} 
Nama Pelatih: {pelatih1.nama}
Umur Pelatih: {pelatih1.umur}
Kode Pegawai: {pelatih1.kode_pegawai}
    ''')
    
def tampil_gym2():
    print(f'''
Kode Tempat Gym: {gym2.kode_gym}
Nama Tempat Gym: {gym2.nama_tempat}
Alamat Jalan Tempat Gym: {gym2.alamat_jalan}
Kelurahan Tempat Gym: {gym2.kelurahan}
Kecamatan Tempat Gym: {gym2.kecamatan}
    ''')
    print(f'''
Daftar Pegawai:
1.
Kode Pegawai: {pegawai3.kode_pegawai}
Nama Pegawai: {pegawai3.nama_pegawai}
Umur Pegawai: {pegawai3.umur_pegawai}
Tempat Kerja Pegawai: {pegawai3.tempat_gym}
2.
Kode Pegawai: {pegawai4.kode_pegawai}
Nama Pegawai: {pegawai4.nama_pegawai}
Umur Pegawai: {pegawai4.umur_pegawai}
Tempat Kerja Pegawai: {pegawai4.tempat_gym}
Pelatih:
Kode Pelatih: {pelatih2.kode_pelatih} 
Nama Pelatih: {pelatih2.nama}
Umur Pelatih: {pelatih2.umur}
Kode Pegawai: {pelatih2.kode_pegawai}
    ''')
# data dinamis
# tempat menyimpan data pelanggan dan alat
daftar_pelanggan = []
daftar_alat = []

# crud
def tambah_pelanggan():
    kode = int(input("Input kode pelanggan: "))
    nama = input("Input nama pelanggan: ") 
    umur = input("Input umur pelanggan: ") 
    pelanggan = Pelanggan(kode, nama, umur)
    daftar_pelanggan.append(pelanggan)
    print("Daftar pelanggan berhasil ditambahkan.")
    
def update_pelanggan():
    kode_pelanggan = int(input("Masukkan ID Pelanggan yang ingin diubah: "))
    pelanggan = next((p for p in daftar_pelanggan if p.kode_pelanggan == kode_pelanggan), None)

    if pelanggan:
        nama_baru = input(f"Nama baru (kosongkan jika tidak diubah, saat ini: {pelanggan.nama}): ")
        umur_baru = input(f"Umur baru (kosongkan jika tidak diubah, saat ini: {pelanggan.umur}): ")

        if nama_baru:
            pelanggan.nama = nama_baru
        if umur_baru:
            pelanggan.umur = int(umur_baru)

        print("✅ Data pelanggan berhasil diupdate.")
    else:
        print("❌ Pelanggan tidak ditemukan.")

def delete_pelanggan():
    kode_pelanggan = int(input("Masukkan ID Pelanggan yang ingin dihapus: "))
    global daftar_pelanggan
    awal = len(daftar_pelanggan)
    daftar_pelanggan = [p for p in daftar_pelanggan if p.kode_pelanggan != kode_pelanggan]

    if len(daftar_pelanggan) < awal:
        print("✅ Pelanggan berhasil dihapus.")
    else:
        print("❌ Pelanggan tidak ditemukan.")

    
def tampil_pelanggan():
    if not daftar_pelanggan:
        print("Belum ada data pelanggan.")
        return
    for p in daftar_pelanggan:
        print(f"Kode: {p.kode_pelanggan}, Nama: {p.nama}, Umur: {p.umur}")

def tambah_alat():
    kode = int(input("Kode Alat: "))
    nama = input("Nama Alat: ")
    berat = int(input("Berat (kg): "))
    alat = Alat(kode, nama, berat)
    daftar_alat.append(alat)
    print("✅ Alat berhasil ditambahkan.")
    
def update_alat():
    kode_alat = int(input("Masukkan Kode Alat yang ingin diubah: "))
    alat = next((a for a in daftar_alat if a.kode_alat == kode_alat), None)

    if alat:
        nama_baru = input(f"Nama alat baru (kosongkan jika tidak diubah, saat ini: {alat.nama}): ")
        berat_baru = input(f"Berat baru (kosongkan jika tidak diubah, saat ini: {alat.berat}): ")

        if nama_baru:
            alat.nama = nama_baru
        if berat_baru:
            alat.berat = int(berat_baru)

        print("✅ Alat berhasil diupdate.")
    else:
        print("❌ Alat tidak ditemukan.")


def delete_alat():
    kode_alat = int(input("Masukkan Kode Alat yang ingin dihapus: "))
    global daftar_alat
    awal = len(daftar_alat)
    daftar_alat = [a for a in daftar_alat if a.kode_alat != kode_alat]

    if len(daftar_alat) < awal:
        print("✅ Alat berhasil dihapus.")
    else:
        print("❌ Alat tidak ditemukan.")

def tampil_alat():
    if not daftar_alat:
        print("❗Tidak ada data alat.")
        return
    for a in daftar_alat:
        print(f"Kode: {a.kode_alat}, Nama: {a.nama}, Berat: {a.berat} kg")

def tambah_alat_ke_pelanggan():
    kode_pelanggan = int(input("Masukkan ID Pelanggan: "))
    kode_alat = int(input("Masukkan Kode Alat: "))
    pelanggan = next((p for p in daftar_pelanggan if p.kode_pelanggan == kode_pelanggan), None)
    alat = next((a for a in daftar_alat if a.kode_alat == kode_alat), None)

    if pelanggan and alat:
        pelanggan.alat_digunakan.append(alat)
        print(f"✅ Alat '{alat.nama}' digunakan oleh {pelanggan.nama}")
    else:
        print("❌ Data tidak ditemukan.")
        
def menu():
    tampil_gym1()
    tampil_gym2()
    while True:
        print("\n===== MENU =====")
        print("1. Tambah Pelanggan")
        print("2. Update Pelanggan")
        print("3. Hapus Pelanggan")
        print("4. Tampilkan Pelanggan")
        print("5. Tambah Alat")
        print("6. Update Alat")
        print("7. Hapus Alat")
        print("8. Tampilkan Alat")
        print("9. Tambah Alat ke Pelanggan")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_pelanggan()
        elif pilihan == "2":
            update_pelanggan()
        elif pilihan == "3":
            delete_pelanggan()
        elif pilihan == "4":
            tampil_pelanggan()
        elif pilihan == "5":
            tambah_alat()
        elif pilihan == "6":
            update_alat()
        elif pilihan == "7":
            delete_alat()
        elif pilihan == "8":
            tampil_alat()
        elif pilihan == "9":
            tambah_alat_ke_pelanggan()
        elif pilihan == "0":
            print("👋 Keluar...")
            main.pilih()
        else:
            print("❌ Pilihan tidak valid.")
