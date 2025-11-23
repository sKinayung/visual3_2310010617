import sys
import mysql.connector


class database(self):
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'perikanan'
        )
