# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 09:15:10 2026

@author: sande
"""



import sqlite3



try:
    with sqlite3.connect("database_SV.db") as dbconnectie:
        resultaat = dbconnectie.execute("SELECT * FROM atleten")
        for atleet in resultaat.fetchall():
            print(atleet)
except sqlite3.Error as e:
    print(f"Database fout: {e}")