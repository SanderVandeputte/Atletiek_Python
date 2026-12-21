# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 10:19:45 2026

@author: sande
"""

from data_layer import database
from domain_layer.klasses import Atleet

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


def nieuwe_atleet(voornaam, achternaam, geboortedatum, club):
    """Gooit een ValueError als de gegevens niet kloppen."""
    voornaam = voornaam.strip()
    achternaam = achternaam.strip()
    if voornaam == "" or achternaam == "":
        raise ValueError("namen zijn verplicht.")
    atleet = Atleet(0, voornaam, achternaam, geboortedatum.strip(), club.strip())
    database.voeg_atleet_toe(atleet)


def wijzig_club(atleet_id, nieuwe_club):
    return database.wijzig_club(atleet_id, nieuwe_club.strip())