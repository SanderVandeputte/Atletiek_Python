# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 08:12:06 2026

@author: sande
"""

import os
import sqlite3

from domain_layer.klasses import Atleet
from domain_layer.klasses import Wedstrijd
from domain_layer.klasses import ResultaatInfo


def verbind():
    pad = os.environ["DB_DATABASE"]   
    return sqlite3.connect(pad)


def alle_atleten():
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT atleet_id, voornaam, achternaam, geboortedatum, club "
        "FROM atleten ORDER BY atleet_id"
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



def alle_disciplines():
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT discipline, eenheid FROM resultaten ORDER BY discipline")
    rijen = cursor.fetchall()
    conn.close()
    return rijen


def alle_resultaten():
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT r.resultaat_id, a.voornaam, a.achternaam, w.naam, r.discipline, r.prestatie, r.eenheid "
        "FROM resultaten r "
        "INNER JOIN atleten a ON r.atleet_id = a.atleet_id "
        "INNER JOIN wedstrijden w ON r.wedstrijd_id = w.wedstrijd_id "
        "ORDER BY r.wedstrijd_id"
    )

    rijen = cursor.fetchall()
    conn.close()
    resultaten = []

    for rij in rijen:
        resultaat = ResultaatInfo(*rij)
        resultaten.append(resultaat)

    return resultaten


def wijzig_club(atleet_id, nieuwe_club):
    """Geeft True terug als de atleet gevonden en aangepast werd."""
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE atleten SET club = ? WHERE atleet_id = ?",
        (nieuwe_club, atleet_id),
    )
    conn.commit()
    gevonden = cursor.rowcount > 0
    conn.close()
    return gevonden


def voeg_atleet_toe(atleet):
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO atleten (voornaam, achternaam, geboortedatum, club) "
        "VALUES (?, ?, ?, ?)",
        (atleet.voornaam, atleet.achternaam, atleet.geboortedatum, atleet.club),
    )
    conn.commit() 
    conn.close()



def voeg_wedstrijd_toe(wedstrijd):
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO wedstrijden (naam, locatie, datum) "
        "VALUES (?, ?, ?)",
        (wedstrijd.naam, wedstrijd.locatie, wedstrijd.datum),
    )
    conn.commit() 
    conn.close()
    
    
def voeg_resultaat_toe(resultaat):
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO resultaten (atleet_id, wedstrijd_id, discipline, prestatie, eenheid) "
       "VALUES (?, ?, ?, ?, ?)",
        (resultaat.atleet_id, resultaat.wedstrijd_id, resultaat.discipline, resultaat.prestatie, resultaat.eenheid),
    )
    conn.commit() 
    conn.close()



def persoonlijke_records(atleet_id):
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT discipline, MIN(prestatie), MAX(prestatie), eenheid "
        "FROM resultaten WHERE atleet_id = ? "
        "GROUP BY discipline, eenheid ORDER BY discipline",
        (atleet_id,),
    )
    rijen = cursor.fetchall()
    conn.close()
    return rijen


def ranglijst(discipline, eenheid):
    if eenheid == "s":
        beste, volgorde = "MIN", "ASC"
    else:
        beste, volgorde = "MAX", "DESC"
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        f"SELECT a.voornaam || ' ' || a.achternaam, a.club, {beste}(r.prestatie) AS score "
        "FROM resultaten r JOIN atleten a ON a.atleet_id = r.atleet_id "
        "WHERE r.discipline = ? "
        f"GROUP BY a.atleet_id ORDER BY score {volgorde}",
        (discipline,),
    )
    rijen = cursor.fetchall()
    conn.close()
    return rijen



def rapport_gegevens():
    conn = verbind()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT a.voornaam, a.achternaam, a.club, w.naam, w.datum, w.locatie, "
        "       r.discipline, r.prestatie, r.eenheid "
        "FROM resultaten r "
        "JOIN atleten a ON a.atleet_id = r.atleet_id "
        "JOIN wedstrijden w ON w.wedstrijd_id = r.wedstrijd_id "
        "ORDER BY r.discipline, a.achternaam"
    )
    rijen = cursor.fetchall()
    conn.close()
    return rijen
