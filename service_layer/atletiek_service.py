# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 10:19:45 2026

@author: sande
"""
import os
import csv
from data_layer import database
from domain_layer.klasses import Atleet
from domain_layer.klasses import Wedstrijd
from domain_layer.klasses import Resultaat
from datetime import datetime


def lijst_atleten():
    return database.alle_atleten()


def zoek_atleten(zoekterm):
    return database.zoek_atleten(zoekterm)



def lijst_wedstrijden():
    return database.alle_wedstrijden()

def zoek_wedstrijd_op_locatie(locatie):
    return database.zoek_wedstrijd_op_locatie(locatie)

def zoek_wedstrijd_op_maand(maand):
    return database.zoek_wedstrijd_op_maand(maand)



def lijst_resultaten():
    return database.alle_resultaten()


def wijzig_club(atleet_id, nieuwe_club):
    return database.wijzig_club(atleet_id, nieuwe_club.strip())


def controleer_datum(datum):
    try:
        geldig = datetime.strptime(datum.strip(), "%d-%m-%Y")
    except ValueError:
        raise ValueError("Datum moet DD-MM-YYYY zijn")
    return geldig.strftime("%d-%m-%Y")


def nieuwe_atleet(voornaam, achternaam, geboortedatum, club):
    voornaam = voornaam.strip()
    achternaam = achternaam.strip()
    if voornaam == "" or achternaam == "":
        raise ValueError("namen zijn verplicht.")
    geboortedatum = controleer_datum(geboortedatum)
    atleet = Atleet(0, voornaam, achternaam, geboortedatum.strip(), club.strip())
    database.voeg_atleet_toe(atleet)
    
    

def nieuwe_wedstrijd(naam, locatie, datum):
    naam = naam.strip()
    locatie = locatie.strip()
    if naam == "" or locatie == "":
        raise ValueError("naam en locatie zijn verplicht.")
    datum = controleer_datum(datum)
    wedstrijd = Wedstrijd(0, naam, locatie, datum.strip())
    database.voeg_wedstrijd_toe(wedstrijd)
    
    
def nieuw_resultaat(atleet_id, wedstrijd_id, discipline, prestatie, eenheid):
    discipline = discipline.strip()
    eenheid = eenheid.strip()

    if discipline == "":
        raise ValueError("Discipline is verplicht.")
    if eenheid not in ("s", "m"):
        raise ValueError("Eenheid moet 's' of 'm' zijn.")
    if prestatie <= 0:
        raise ValueError("Prestatie moet groter zijn dan 0.")
        
        
    atleet_ids = []
    for atleet in database.alle_atleten():
        atleet_ids.append(atleet.id)
    if atleet_id not in atleet_ids:
        raise ValueError("Die atleet bestaat niet.")

    wedstrijd_ids = []
    for wedstrijd in database.alle_wedstrijden():
        wedstrijd_ids.append(wedstrijd.id)
    if wedstrijd_id not in wedstrijd_ids:
        raise ValueError("Die wedstrijd bestaat niet.")
    
    resultaat = Resultaat(0, atleet_id, wedstrijd_id, discipline, prestatie, eenheid)
    database.voeg_resultaat_toe(resultaat)

    
def lijst_disciplines():
    return database.alle_disciplines()


def normaliseer_discipline(naam):
    return naam.strip().capitalize()
    
    
def persoonlijke_records(atleet_id):
    records = []
    for discipline, laagste, hoogste, eenheid in database.persoonlijke_records(atleet_id):
        if eenheid == "s":
            beste = laagste
        else:
            beste = hoogste
        records.append((discipline, beste, eenheid))
    return records


def ranglijst(discipline, eenheid):
    return database.ranglijst(discipline, eenheid)


def maak_csv_rapport():
    rijen = database.rapport_gegevens()
    map_naam = os.environ.get("RAPPORT_MAP", "rapporten")
    os.makedirs(map_naam, exist_ok=True)
    pad = os.path.join(map_naam, "resultaten.csv")   # wordt telkens overschreven

    with open(pad, "w", newline="", encoding="utf-8-sig") as bestand:
        schrijver = csv.writer(bestand, delimiter=";")
        schrijver.writerow(["Voornaam", "Achternaam", "Club", "Wedstrijd", "Datum",
                            "Locatie", "Discipline", "Prestatie", "Eenheid"])
        schrijver.writerows(rijen)
    return pad