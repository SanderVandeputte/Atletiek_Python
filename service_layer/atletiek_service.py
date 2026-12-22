# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 10:19:45 2026

@author: sande
"""
import os
from data_layer import database
from domain_layer.klasses import Atleet
from domain_layer.klasses import Wedstrijd
from domain_layer.klasses import Resultaat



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



def nieuwe_atleet(voornaam, achternaam, geboortedatum, club):
    voornaam = voornaam.strip()
    achternaam = achternaam.strip()
    if voornaam == "" or achternaam == "":
        raise ValueError("namen zijn verplicht.")
    atleet = Atleet(0, voornaam, achternaam, geboortedatum.strip(), club.strip())
    database.voeg_atleet_toe(atleet)
    
    

def nieuwe_wedstrijd(naam, locatie, datum):
    naam = naam.strip()
    locatie = locatie.strip()
    if naam == "" or locatie == "":
        raise ValueError("naam en locatie zijn verplicht.")
    wedstrijd = Wedstrijd(0, naam, locatie, datum.strip())
    database.voeg_wedstrijd_toe(wedstrijd)
    
    
def nieuw_resultaat(atleet_id, wedstrijd_id, discipline, prestatie, eenheid):
    discipline = discipline.strip()
    eenheid = eenheid.strip()

    if discipline == "" or eenheid == "":
        raise ValueError("Discipline en eenheid zijn verplicht.")

    resultaat = Resultaat(0, atleet_id, wedstrijd_id, discipline, prestatie, eenheid)
    database.voeg_resultaat_toe(resultaat)
    
    
def lijst_disciplines():
    return database.alle_disciplines()


def normaliseer_discipline(naam):
    return naam.strip().capitalize()
    
    
def persoonlijke_records(atleet_id):
    return database.persoonlijke_records(atleet_id)


def ranglijst(discipline):
    """Atleten van best naar slechtst: bij tijd (s) wint de laagste, bij afstand (m) de grootste."""
    rijen = database.beste_per_atleet(discipline)
    if len(rijen) == 0:
        return []
    is_tijd = rijen[0][3] == "s"
    rijen.sort(key=lambda rij: rij[2], reverse=not is_tijd)
    return rijen



def controleer_admin_wachtwoord(wachtwoord):
    """True als het wachtwoord klopt met ADMIN_WACHTWOORD uit het .env-bestand."""
    verwacht = os.environ.get("ADMIN_WACHTWOORD")
    return verwacht is not None and verwacht != "" and wachtwoord == verwacht