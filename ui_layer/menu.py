# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 10:20:35 2026

@author: sande
"""

from service_layer import atletiek_service as service


def toon_atleten(atleten):
    if len(atleten) == 0:
        print("Geen atleten gevonden.")
    for atleet in atleten:
        print(f"  [{atleet.id}] {atleet.volledige_naam()} ({atleet.geboortedatum}) {atleet.club}")


def toon_wedstrijden(wedstrijden):
    if len(wedstrijden) == 0:
        print("geen wedstrijden gevonden.")
    for wedstrijd in wedstrijden:
        print (f" [{wedstrijd.id}] {wedstrijd.naam} {wedstrijd.locatie} {wedstrijd.datum}")


def toon_resultaten(resultaten):
    if len(resultaten) == 0:
        print("Geen resultaten gevonden.")

    for resultaat in resultaten:
        print(f"[{resultaat.id}] {resultaat.voornaam} {resultaat.achternaam} - {resultaat.wedstrijdnaam} - {resultaat.discipline}: {resultaat.prestatie} {resultaat.eenheid}")


def toon_alle_atleten():
    toon_atleten(service.lijst_atleten())


def zoek_atleet():
    zoekterm = input("Zoekterm (naam of club): ")
    toon_atleten(service.zoek_atleten(zoekterm))
    
    
    
def toon_alle_wedstrijden():
    toon_wedstrijden(service.lijst_wedstrijden())
    
    
def zoek_wedstrijd_op_locatie():
    locatie = input("Zoekterm (locatie): ")
    toon_wedstrijden(service.zoek_wedstrijd_op_locatie(locatie))
    
    
def zoek_wedstrijd_op_maand():
    maand = input("Zoekterm (Maand (voluit geschreven)): ")
    toon_wedstrijden(service.zoek_wedstrijd_op_maand(maand))



def toon_alle_resultaten():
    toon_resultaten(service.lijst_resultaten())



MENU = {
    "1": ("Alle atleten tonen", toon_alle_atleten),
    "2": ("Atleet zoeken", zoek_atleet),
    "3": ("Alle wedstrijden tonen", toon_alle_wedstrijden),
    "4": ("Wedstrijd zoeken op locatie", zoek_wedstrijd_op_locatie),
    "5": ("Wedstrijd zoeken op maand", zoek_wedstrijd_op_maand),
    "6": ("Alle resultaten tonen", toon_alle_resultaten),
}


def start_menu():
    while True:
        print("\n=== Atletiek-tool ===")
        for nummer, (tekst, _) in MENU.items():
            print(f"{nummer}. {tekst}")
        print("0. Afsluiten")
        keuze = input("Keuze: ").strip()
        if keuze == "0":
            print("Tot ziens!")
            break
        elif keuze in MENU:
            MENU[keuze][1]()
        else:
            print("Ongeldige keuze.")