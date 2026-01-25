import sys
import mysql.connector


class crud_ikan:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'visual3_2310010617'
        )

    def simpanIkan(self, id, namaIkan, pakan, jenisAir):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("INSERT INTO ikan (id_ikan, nama_ikan, pakan, jenis_air) VALUE (%s,%s,%s,%s)",
        (id, namaIkan, pakan, jenisAir))
        self.koneksi.commit()
        aksiCur.close()

    def ubahIkan(self, id, namaIkan, pakan, jenisAir):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("UPDATE ikan SET nama_ikan=%s, pakan=%s, jenis_air=%s WHERE id_ikan=%s",
        (namaIkan, pakan, jenisAir, id))
        self.koneksi.commit()
        aksiCur.close()

    def hapusIkan(self, id):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("DELETE FROM ikan WHERE id_ikan=%s",
        (id,))
        self.koneksi.commit()
        aksiCur.close()

    def dataIkan(self):
        aksiCur = self.koneksi.cursor(dictionary=True)
        aksiCur.execute("SELECT * FROM ikan ORDER BY id_ikan ASC")
        return aksiCur.fetchall()

    def filterIkan (self,cari):
            aksiCur = self.koneksi.cursor(dictionary=True)
            aksiCur.execute("SELECT * FROM ikan WHERE nama_ikan LIKE %s",[f"%{cari}%"])
            return aksiCur.fetchall()

class crud_kolam:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'visual3_2310010617'
        )

    def simpanKolam(self, id, namaKolam, kapasitas, luas, jenisAir):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("INSERT INTO kolam (id_kolam, nama_kolam, kapasitas_ikan, luas_m2, jenis_air) VALUE (%s,%s,%s,%s,%s)",
        (id, namaKolam, kapasitas, luas, jenisAir))
        self.koneksi.commit()
        aksiCur.close()

    def ubahKolam(self, id, namaKolam, kapasitas, luas, jenisAir):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("UPDATE kolam SET nama_kolam=%s, kapasitas_ikan=%s, luas_m2=%s, jenis_air=%s WHERE id_kolam=%s",
        (namaKolam, kapasitas, luas, jenisAir, id))
        self.koneksi.commit()
        aksiCur.close()

    def hapusKolam(self, id):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("DELETE FROM kolam WHERE id_kolam=%s",
        (id,))
        self.koneksi.commit()
        aksiCur.close()

    def dataKolam(self):
        aksiCur = self.koneksi.cursor(dictionary=True)
        aksiCur.execute("SELECT * FROM kolam ORDER BY id_kolam ASC")
        return aksiCur.fetchall()

    def filterKolam (self,cari):
        aksiCur = self.koneksi.cursor(dictionary=True)
        aksiCur.execute("SELECT * FROM kolam WHERE nama_kolam LIKE %s",[f"%{cari}%"])
        return aksiCur.fetchall()


class crud_pemeliharaan:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'visual3_2310010617'
        )

    def simpanPemeliharaan(self, id, kolam, jenis):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("INSERT INTO pemeliharaan (id_pemeliharaan, nama_kolam, jenis_kegiatan) VALUE (%s,%s,%s)",
        (id, kolam, jenis))
        self.koneksi.commit()
        aksiCur.close()

    def ubahPemeliharaan(self, id, kolam, jenis):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("UPDATE pemeliharaan SET nama_kolam=%s, jenis_kegiatan=%s WHERE id_pemeliharaan=%s",
        (kolam, jenis, id))
        self.koneksi.commit()
        aksiCur.close()

    def hapusPemeliharaan(self, id):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("DELETE FROM pemeliharaan WHERE id_pemeliharaan=%s",
        (id,))
        self.koneksi.commit()
        aksiCur.close()

    def dataPemeliharaan(self):
        aksiCur = self.koneksi.cursor(dictionary=True)
        aksiCur.execute("SELECT * FROM pemeliharaan ORDER BY id_pemeliharaan ASC")
        return aksiCur.fetchall()

    def filterPemeliharaan (self,cari):
        aksiCur = self.koneksi.cursor(dictionary=True)
        aksiCur.execute("SELECT * FROM pemeliharaan WHERE jenis_kegiatan LIKE %s",[f"%{cari}%"])
        return aksiCur.fetchall()

class crud_panen:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'visual3_2310010617'
        )

    def simpanPanen(self, id, kolam, ikan, jumlah, berat):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("INSERT INTO panen (id_panen, nama_kolam, nama_ikan, jumlah_ikan, berat_total_kg) VALUE (%s,%s,%s,%s,%s)",
        (id, kolam, ikan, jumlah, berat))
        self.koneksi.commit()
        aksiCur.close()

    def ubahPanen(self, id, kolam, ikan, jumlah, berat):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("UPDATE panen SET nama_kolam=%s, nama_ikan=%s, jumlah_ikan=%s, berat_total_kg=%s WHERE id_panen=%s",
        (kolam, ikan, jumlah, berat, id))
        self.koneksi.commit()
        aksiCur.close()

    def hapusPanen(self, id):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("DELETE FROM panen WHERE id_panen=%s",
        (id,))
        self.koneksi.commit()
        aksiCur.close()

    def dataPanen(self):
        aksiCur = self.koneksi.cursor(dictionary=True)
        aksiCur.execute("SELECT * FROM panen ORDER BY id_panen ASC")
        return aksiCur.fetchall()

    def filterPanen (self,cari):
        aksiCur = self.koneksi.cursor(dictionary=True)
        aksiCur.execute("SELECT * FROM panen WHERE nama_kolam LIKE %s",[f"%{cari}%"])
        return aksiCur.fetchall()

class ujiKoding:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'uji_koding'
        )

    def simpanBarang(self, id, namaBarang, hargaBarang):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("INSERT INTO barang (kode_barang, nama_barang, harga) VALUE (%s,%s,%s)",
        (id, namaBarang, hargaBarang))
        self.koneksi.commit()
        aksiCur.close()

    def hapusBarang(self, id):
        aksiCur = self.koneksi.cursor()
        aksiCur.execute("DELETE FROM barang WHERE kode_barang=%s",
        (id))
        self.koneksi.commit()
        aksiCur.close()
