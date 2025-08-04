import random
import main

def straight(a, b, c, d, e):
    kartu_straigth = {
        "2":2, "3": 3, "4": 4, "5": 5, "6": 6, '7': 7, '8': 8, "9": 9, "10":10, "J": 11, "Q": 12, "K": 13, "A": 14
    }
     #mencari kartu straight, mengkonversi kartu ke nilai numerik
    kartu_satu_val = kartu_straigth[a]
    kartu_dua_val = kartu_straigth[b]
    kartu_tiga_val = kartu_straigth[c]
    kartu_empat_val = kartu_straigth[d]
    kartu_lima_val = kartu_straigth[e]
    
    kartu_low = kartu_straigth.copy()
    kartu_low["A"] = 1
    kartu_angka = sorted([kartu_satu_val, kartu_dua_val, kartu_tiga_val, kartu_empat_val, kartu_lima_val])#mengurutkan kartu
    if kartu_angka[1] == kartu_angka[0] + 1 and kartu_angka[2] == kartu_angka[1] + 1 and kartu_angka[3] == kartu_angka[2] + 1 and kartu_angka[4] == kartu_angka[3] + 1:#memeriksa apakah kartu berurutan
        return "Kartu Straight"
    return None

def mulai():
    angka_kartu = ["2", "3", "4", "5", "6","7", "8", "9", "10", "J", "Q", "K", "A"]
    jenis_kartu = ["hati", "waru", "wajik", "keriting"]
    
    dek = [(angka, jenis) for angka in angka_kartu for jenis in jenis_kartu]#membuat dek kartu
    kartu_pilihan = random.sample(dek, 5)#mengambil 5 pilihan kartu secara random
    
    hanya_angka = []
    hanya_huruf = []
    print("")
    for i, (angka, jenis) in enumerate(kartu_pilihan, 1):#mencetak angka kartu
        print(f"kartu {i}: {angka} {jenis}")
        hanya_angka.append(angka)
        hanya_huruf.append(jenis)
    
    muncul_angka = {angka: hanya_angka.count(angka) for angka in hanya_angka}#mencari banyak kemunculan angka
    muncul_huruf = {jenis: hanya_huruf.count(jenis) for jenis in hanya_huruf}#mencari banyak kemunculan jenis
    straight_valid = straight(hanya_angka[0], hanya_angka[1], hanya_angka[2], hanya_angka[3], hanya_angka[4])#mencari kartu straight
    royal_flush = {"10", "J", "Q", "K", "A"}
    #mengecek kombinasi
    if set(hanya_angka) == royal_flush and list(muncul_huruf.values()).count(5) == 1:
        print("\nRoyal Flush.")
    elif straight_valid and list(muncul_huruf.values()).count(5) == 1:
        print("\nStraight Flush.")
    elif 4 in muncul_angka.values():
        print("\nFour of a Kind.")
    elif 3 in muncul_angka.values() and 2 in muncul_angka.values():
        print("\nFull House.")
    elif list(muncul_huruf.values()).count(5) == 1:
        print("\nFlush.")
    elif straight_valid:
        print("\nStraight.")
    elif 3 in muncul_angka.values():
        print("\nThree of a kind.")
    elif list(muncul_angka.values()).count(2) == 2:
        print("\nTwo Pair.")
    elif 2 in muncul_angka.values() and list(muncul_angka.values()).count(2) == 1:
        print("\nPair.")
    else:
        print("\nHigh Card.")
        
    konfirm = input("\nApakah ingin bermain lagi? (y/n): ").lower()
    if konfirm == "y":
        main.pilihan_poker()
    else:
        main.pilih()
        
if __name__ == "__main__":
    mulai()