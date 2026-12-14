# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 14:31:47 2026

@author: sande
"""

import sqlite3
from domain_layer.atleet import Atleet
from environs import Env

env = Env()
env.ead_env()

db_host = env.str("DB_DATABASE")

"""try:
    with sqlite3.connect("database_SV.db") as dbconnectie:
        resultaat = dbconnectie.execute("SELECT * FROM atleten")
        for atleet in resultaat.fetchall():
            print(atleet)
except sqlite3.Error as e:
    print(f"Database fout: {e}")"""
    
    
def get_atleet(customer_id):
    conn = sqlite3.connect(db_host)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM atleten WHERE id = ?",
                   (customer_id,))
    row = cursor.fetchone()
    conn.close()
    return Atleet(*row) if row else None