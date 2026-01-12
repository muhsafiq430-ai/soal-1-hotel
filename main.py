from models import StandardRoom, SuiteRoom

def jalankan_aplikasi():
    print("=== SISTEM RESERVASI HOTEL (UAS OOP) ===")
    
    kamar_std = StandardRoom("101")
    kamar_vip = SuiteRoom("VIP-99")
    
    print("\n[Info Awal]")
    print(kamar_std.info_dasar())
    print(kamar_vip.info_dasar())
    
    daftar_booking = [
        (kamar_std, 3), 
        (kamar_vip, 2)  
    ]
    
    print("\n--- Proses Transaksi ---")
    for kamar, durasi in daftar_booking:
        if kamar.get_status() == "Tersedia":
            kamar.set_status("Terisi")
            
            total = kamar.hitung_biaya(durasi)
            
            print(f"Berhasil booking {kamar.nomor_kamar} untuk {durasi} malam.")
            print(f"Total Bayar: Rp {total:,.0f}")
        else:
            print(f"Kamar {kamar.nomor_kamar} tidak tersedia.")

if __name__ == "__main__":
    jalankan_aplikasi()