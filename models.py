from abc import ABC, abstractmethod

class Kamar(ABC):
    def __init__(self, nomor_kamar, harga_dasar):
        self.nomor_kamar = nomor_kamar
        self.harga_dasar = harga_dasar
        
        self.__status = "Tersedia"

    def get_status(self):
        return self.__status

    def set_status(self, status_baru):
        list_valid = ["Tersedia", "Terisi", "Maintenance"]
        if status_baru in list_valid:
            self.__status = status_baru
        else:
            print(f"[Error] Status '{status_baru}' tidak valid!")

    @abstractmethod
    def hitung_biaya(self, durasi_inap):
        pass

    def info_dasar(self):
        return f"Kamar No: {self.nomor_kamar} | Status: {self.__status}"

class StandardRoom(Kamar):
    def __init__(self, nomor_kamar):
        super().__init__(nomor_kamar, 300000)  
    def hitung_biaya(self, durasi_inap):
        return self.harga_dasar * durasi_inap

class SuiteRoom(Kamar):
    def __init__(self, nomor_kamar):
        super().__init__(nomor_kamar, 1000000) 

    def hitung_biaya(self, durasi_inap):
        biaya_layanan = 50000 * durasi_inap
        total = (self.harga_dasar * durasi_inap) + biaya_layanan
        return total