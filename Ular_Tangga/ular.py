#PROGRAM MEMBUAT ULAR TANGGA BERBASIS TEKS
import random #import random untuk dadu
from time import sleep
import main

ular = {
        33: 7, 43: 17, 61: 2,88:35, 98: 79
    }#buat dictionary untuk ular

tangga = {
        3: 39, 6: 16, 29: 50, 56: 77, 68: 92, 85: 95
    }#dictionary untuk tangga
    
def putar_dadu():
    return random.randint(1, 6)#memutar dadu

def posisi():
    sleep(1.2)
    print("\nPosisi ular dan tangga: ")
    print("\nUlar berada di posisi:")
    for start, end in ular.items():
        print(f"{start} ke {end}")
    
    print("\nTangga berada di posisi:")
    for start, end in tangga.items():
        print(f"{start} ke {end}")
    
def mulai():
    posisi()
    papan = 100
    while True:
        pemain_input = input("\nJumlah pemain: ")
        try:
            pemain = int(pemain_input)
            if 2 <= pemain <= 4:
                break
            else:
                print("Jumlah pemain melebihi maksimal atau kurang dari minimum.")
        except ValueError:
            print("Input salah. Masukkan angka antara 2 sampai 4.")

    jumlah_pemain = []
    posisi_pemain = []
    for i in range(1, pemain+1):
        a = input(f"Input nama pemain {i}: ")
        jumlah_pemain.append(a)
        posisi_pemain.append(0)
        
    print("\nPara pemain:")
    for index, nama in enumerate(jumlah_pemain, 1):
        print(f"Pemain {index}: {nama}")
    
    sleep(1)
    print("Memproses permainan...")
    sleep(1.2)
    print("\nHasil log permainan: ")
    sleep(1)
    
    while True:
        for giliran in range(len(jumlah_pemain)):
            dadu = putar_dadu()
            print(f"\n{jumlah_pemain[giliran]} Dapat 🎲 {dadu}")
            posisi_pemain[giliran] += dadu
            if posisi_pemain[giliran] in ular:
                print(f"{jumlah_pemain[giliran]} Dapat Ular 🐍 di {posisi_pemain[giliran]}")
                print(f"{jumlah_pemain[giliran]} dari {posisi_pemain[giliran]} ke posisi {ular[posisi_pemain[giliran]]}")
                posisi_pemain[giliran] = ular[posisi_pemain[giliran]]
            elif posisi_pemain[giliran] in tangga:
                tangga.get(posisi_pemain[giliran], posisi_pemain[giliran])
                print(f"{jumlah_pemain[giliran]} Dapat Tangga 🪜 di {posisi_pemain[giliran]}")
                print(f"{jumlah_pemain[giliran]} dari {posisi_pemain[giliran]} ke posisi {tangga[posisi_pemain[giliran]]}")
                posisi_pemain[giliran] = tangga[posisi_pemain[giliran]]
            else:
                print(f"{jumlah_pemain[giliran]} posisi {posisi_pemain[giliran]}")
            if posisi_pemain[giliran] > papan:
                mundur = posisi_pemain[giliran] - papan
                posisi_pemain[giliran] = papan - mundur
                print(f"{jumlah_pemain[giliran]} Dapat lebih dari 100. \nPosisi {posisi_pemain[giliran]}")
            if posisi_pemain[giliran] == papan:
                print(f"{jumlah_pemain[giliran]} Telah Menang 🥳.")
                konfirm = input("\nApakah lanjut bermain? (y/n): ").lower()
                if konfirm != "y":
                    main.pilih()
                else:
                    mulai()
if __name__ == "__main__":
    mulai()