import socket
from Ular_Tangga import ular
from Poker import auto, manual
from erd import erd
from time import sleep

PC_NAME = socket.gethostname()
def pembuka():
    simbol = "="
    pembuka = (f"Selamat datang {PC_NAME} di Project saya...")
    print(simbol * len(pembuka))
    print(pembuka)
    print(simbol * len(pembuka))

def keluar():
    for i in range(3, 0, -1):
        sleep(1)
        print(i, "...")
    print("Terimakasih telah bermain.")
    exit()

def pilihan_poker():
    try:
        b = int(input("\nPilih mode untuk permainan Poker. \n1. Auto \n2. Manual \n3. Kembali \nPilihan: "))
        if b == 1:
            auto.mulai()
        elif b == 2:
            manual.mulai()
        elif b == 3:
            pilih()
        else:
            print("Pilihan tidak valid. Input ulang\n")
            pilihan_poker()
    except ValueError:
        print("Input tidak valid. Masukkan angka yang sesuai.")
        pilihan_poker()
        
def pilih():
    try:
        a = int(input("\nDaftar Pilihan Program: \n1. Ular tangga \n2. Poker \n3. ERD \n4. Keluar \nSilahkan pilih nomor: "))
        if a == 1:
            ular.mulai()
        elif a == 2:
            pilihan_poker()
        elif a == 3:
            erd.menu()
        elif a == 4:
            keluar()
        else:
            print("Pilihan tidak valid. Silahkan pilih game.")
            pilih()
    except ValueError:
        print("Pilihan tidak valid. Masukkan menu pilihan yang sesuai")
        pilih()

def main():
    pembuka()
    pilih()
    
if __name__ == "__main__":
    main()