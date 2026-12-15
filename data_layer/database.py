# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 08:12:06 2026

@author: sande
"""

import os
import sqlite3

from domain_layer.klasses import Atleet
from domain_layer.klasses import Wedstrijd


def verbind():
    pad = os.environ["DB_DATABASE"]   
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




def alle_wedstrijden():
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT wedstrijd_id, naam, locatie, datum "
        "FROM wedstrijden ORDER BY wedstrijd_id"
    )
    rijen = cursor.fetchall()
    conn.close()
    wedstrijden = []
    for rij in rijen:
        wedstrijd = Wedstrijd(*rij)
        wedstrijden.append(wedstrijd)
    return wedstrijden



def zoek_wedstrijd_op_locatie(locatie):
    conn = verbind()
    cursor = conn.cursor()
    gegeven = f"%{locatie}%"
    cursor.execute(
        "SELECT wedstrijd_id, naam, locatie, datum "
        "FROM wedstrijden WHERE locatie LIKE ?",
        (gegeven,)
    )
    rijen = cursor.fetchall()
    conn.close()
    wedstrijden = []
    for rij in rijen:
        wedstrijd = Wedstrijd(*rij)
        wedstrijden.append(wedstrijd)
    return wedstrijden



def zoek_wedstrijd_op_maand(maand):

    maanden = {
        "januari": "01",
        "februari": "02",
        "maart": "03",
        "april": "04",
        "mei": "05",
        "juni": "06",
        "juli": "07",
        "augustus": "08",
        "september": "09",
        "oktober": "10",
        "november": "11",
        "december": "12"
    }

    maandnummer = maanden.get(maand.lower())

    if maandnummer is None:
        return []

    conn = verbind()
    cursor = conn.cursor()
    gegeven = f"%-{maandnummer}-%"
    cursor.execute(
        "SELECT wedstrijd_id, naam, locatie, datum "
        "FROM wedstrijden WHERE datum LIKE ?",
        (gegeven,)
    )
    rijen = cursor.fetchall()
    conn.close()

    wedstrijden = []
    for rij in rijen:
        wedstrijd = Wedstrijd(*rij)
        wedstrijden.append(wedstrijd)

    return wedstrijden
