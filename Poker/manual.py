import main

def straight(a, b, c, d, e):
    kartu_straight = {
        "2":2, "3": 3, "4": 4, "5": 5, "6": 6, '7': 7, '8': 8, "9": 9, "10":10, "J": 11, "Q": 12, "K": 13, "A": 14
    }
    
    kartu_satu_val = kartu_straight[a]
    kartu_dua_val = kartu_straight[b]
    kartu_tiga_val = kartu_straight[c]
    kartu_empat_val = kartu_straight[d]
    kartu_lima_val = kartu_straight[e]
    
    kartu_low = kartu_straight.copy()
    kartu_low["A"] = 1
    
    kartu_angka = sorted([kartu_satu_val, kartu_dua_val, kartu_tiga_val, kartu_empat_val, kartu_lima_val])#mengurutkan kartu
    if kartu_angka[1] == kartu_angka[0] + 1 and kartu_angka[2] == kartu_angka[1] + 1 and kartu_angka[3] == kartu_angka[2] + 1 and kartu_angka[4] == kartu_angka[3] + 1:#memeriksa apakah kartu berurutan
        return "Kartu Straight"
    return None

def mulai():
    angka_kartu = ["2", "3", "4", "5", "6","7", "8", "9", "10", "J", "Q", "K", "A"]
    jenis_kartu = ["hati", "waru", "wajik", "keriting"]
    
    kartu_terpilih = []
    
    print("")
    for i in range(1, 6):
        while True:
            kartu = input(f"Kartu {i} (contoh: 10 hati): ")
            kartu_valid = kartu.strip().split(" ")
            if len(kartu_valid) != 2:
                print("Format salah. Masukkan angka dan jenis kartu, contoh: 10 hati")
                continue
            angka = kartu_valid[0].upper()
            jenis = kartu_valid[1].lower()
            if angka not in [a.upper() for a in angka_kartu] or jenis not in jenis_kartu:
                print("Kartu tidak valid.")
                continue
            if (angka, jenis) in kartu_terpilih:
                print("Kartu sudah diinputkan sebelumnya.")
                continue
            kartu_terpilih.append((angka, jenis))
            break
        
    angka_kartu_valid = [a for a, _ in kartu_terpilih]
    jenis_kartu_valid = [j for _, j in kartu_terpilih]    
    
    muncul_angka = {angka: angka_kartu_valid.count(angka) for angka in angka_kartu_valid}#mencari banyak kemunculan angka
    muncul_huruf = {jenis: jenis_kartu_valid.count(jenis) for jenis in jenis_kartu_valid}#mencari banyak kemunculan jenis
    straight_valid = straight(angka_kartu_valid[0], angka_kartu_valid[1], angka_kartu_valid[2], angka_kartu_valid[3], angka_kartu_valid[4])#mencari kartu straight
    royal_flush = {"10", "J", "Q", "K", "A"}
    #mengecek kombinasi
    if set(angka_kartu_valid) == royal_flush and list(muncul_huruf.values()).count(5) == 1:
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
    