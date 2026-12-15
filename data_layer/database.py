# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 08:12:06 2026

@author: sande
"""

import os
import sqlite3

from domain_layer.klasses import Atleet


def verbind():
    pad = os.environ["DB_DATABASE"]   # komt uit je .env-bestand
    return sqlite3.connect(pad)


def alle_atleten():
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT atleet_id, voornaam, achternaam, geboortedatum, club "
        "FROM atleten ORDER BY achternaam, voornaam"
    )
    rijen = cursor.fetchall()
    conn.close()
    atleten = []
    for rij in rijen:
        atleet = Atleet(*rij)
        atleten.append(atleet)
    return atleten

def zoek_atleten(naam):
    conn = verbind()
    cursor = conn.cursor()
    gegeven = f"%{naam}%"
    cursor.execute(
        "SELECT atleet_id, voornaam, achternaam, geboortedatum, club "
        "FROM atleten WHERE voornaam LIKE ? OR achternaam LIKE ? OR club LIKE ?",
        (gegeven, gegeven, gegeven),
    )
    rijen = cursor.fetchall()
    conn.close()
    atleten = []
    for rij in rijen:
        atleet = Atleet(*rij)
        atleten.append(atleet)
    return atleten