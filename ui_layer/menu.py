# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 10:20:35 2026

@author: sande
"""
import os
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
        print(f" [{wedstrijd.id}] {wedstrijd.naam} {wedstrijd.locatie} {wedstrijd.datum}")


def toon_resultaten(resultaten):
    if len(resultaten) == 0:
        print("Geen resultaten gevonden.")
    for resultaat in resultaten:
        print(f"[{resultaat.id}] {resultaat.voornaam} {resultaat.achternaam} - {resultaat.wedstrijdnaam} - "
              "{resultaat.discipline}: {resultaat.prestatie} {resultaat.eenheid}")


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
    
    
def vraag_getal(vraag):
    while True:
        try:
            return int(input(vraag))
        except ValueError:
            print("Geef een geldig getal in.")
            
    
     
def wijzig_club():
    toon_atleten(service.lijst_atleten())
    atleet_id = vraag_getal("Id van de atleet: ")
    nieuwe_club = input("Nieuwe club: ")
    if service.wijzig_club(atleet_id, nieuwe_club):
        print("Club aangepast.")
    else:
        print("Geen atleet gevonden met dat id.")
          
def voeg_atleet_toe():
    voornaam = input("Voornaam: ")
    achternaam = input("Achternaam: ")
    geboortedatum = input("Geboortedatum (DD-MM-YYYY): ")
    club = input("Club: ")
    try:
        service.nieuwe_atleet(voornaam, achternaam, geboortedatum, club)
        print("Atleet toegevoegd.")
    except ValueError as fout:
        print(f"Fout: {fout}")


def voeg_wedstrijd_toe():
    naam = input("Naam: ")
    locatie = input("Locatie: ")
    datum = input("Datum (DD-MM-YYYY): ")
    try:
        service.nieuwe_wedstrijd(naam, locatie, datum)
        print("Wedstrijd toegevoegd.")
    except ValueError as fout:
        print(f"Fout: {fout}")    
        
        
def kommagetal (vraag):
    while True:
        try:
            return float(input(vraag).replace(",", "."))
        except ValueError:
            print("Geef een geldig kommagetal in.")
        
        
def voeg_resultaat_toe():
    toon_atleten(service.lijst_atleten())
    atleet_id = vraag_getal("ID van de atleet: ")
    wedstrijd_id = vraag_getal("ID van de wedstrijd: ")
    gekozen = kies_discipline()
    if gekozen is None:
        return
    discipline, eenheid = gekozen
    prestatie = kommagetal("Prestatie: ")


    try:
        service.nieuw_resultaat(
            atleet_id, wedstrijd_id, discipline, prestatie, eenheid
        )
        print("Resultaat toegevoegd.")
    except ValueError as fout:
        print(f"Fout: {fout}")
        
        
        
def toon_persoonlijke_records():
    toon_atleten(service.lijst_atleten())
    atleet_id = vraag_getal("Id van de atleet: ")
    records = service.persoonlijke_records(atleet_id)
    if len(records) == 0:
        print("Geen resultaten gevonden voor deze atleet.")
    for discipline, beste, eenheid in records:
        print(f"  {discipline}: {beste} {eenheid}")


def kies_discipline():
    disciplines = service.lijst_disciplines()
    for nummer, (naam, eenheid) in enumerate(disciplines, start=1):
        print(f"  {nummer}. {naam} ({eenheid})")
    print("  0. Nieuwe discipline")
    keuze = vraag_getal("Kies een discipline: ")

    if 1 <= keuze <= len(disciplines):
        return disciplines[keuze - 1]

    if keuze == 0:
        naam = service.normaliseer_discipline(input("Naam van de nieuwe discipline: "))
        if naam == "":
            print("Naam is verplicht.")
            return None
        for bestaande_naam, bestaande_eenheid in disciplines:
            if bestaande_naam.lower() == naam.lower():
                print(f"{bestaande_naam} bestaat al, die wordt gebruikt.")
                return bestaande_naam, bestaande_eenheid
        eenheid = input("Eenheid (s = tijd, m = afstand/hoogte): ").strip().lower()
        if eenheid not in ("s", "m"):
            print("Eenheid moet 's' of 'm' zijn.")
            return None
        return naam, eenheid

    print("Ongeldige keuze.")
    return None


def toon_ranglijst():
    disciplines = service.lijst_disciplines()
    if len(disciplines) == 0:
        print("Er zijn nog geen resultaten.")
        return
    for nummer, (naam, eenheid) in enumerate(disciplines, start=1):
        print(f"  {nummer}. {naam} ({eenheid})")
    keuze = vraag_getal("Kies een discipline (nummer): ")
    if keuze < 1 or keuze > len(disciplines):
        print("Ongeldige keuze.")
        return
    discipline, eenheid = disciplines[keuze - 1]
    print(f"\nRanglijst {discipline}:")
    plaats = 1
    for naam, club, score in service.ranglijst(discipline, eenheid):
        print(f"  {plaats}. {naam} ({club}) - {score} {eenheid}")
        plaats = plaats + 1



def atleten_menu():
    while True:
        print("\n=== Atleten ===")
        print("1. Alle atleten tonen")
        print("2. Atleet zoeken")
        print("3. Persoonlijke records van een atleet")
        print("0. Terug")
        keuze = input("Keuze: ").strip()
        if keuze == "1":
            toon_alle_atleten()
        elif keuze == "2":
            zoek_atleet()
        elif keuze == "3":
            toon_persoonlijke_records()
        elif keuze == "0":
            break
        else:
            print("Ongeldige keuze.")


def wedstrijden_menu():
    while True:
        print("\n=== Wedstrijden ===")
        print("1. Alle wedstrijden tonen")
        print("2. Wedstrijd zoeken op locatie")
        print("3. Wedstrijd zoeken op maand")
        print("0. Terug")
        keuze = input("Keuze: ").strip()
        if keuze == "1":
            toon_alle_wedstrijden()
        elif keuze == "2":
            zoek_wedstrijd_op_locatie()
        elif keuze == "3":
            zoek_wedstrijd_op_maand()
        elif keuze == "0":
            break
        else:
            print("Ongeldige keuze.")


def resultaten_menu():
    while True:
        print("\n=== Resultaten ===")
        print("1. Alle resultaten tonen")
        print("2. Ranglijst per discipline")
        print("3. Rapport exporteren (CSV)")
        print("0. Terug")
        keuze = input("Keuze: ").strip()
        if keuze == "1":
            toon_alle_resultaten()
        elif keuze == "2":
            toon_ranglijst()
        elif keuze == "3":
            exporteer_rapport()
        elif keuze == "0":
            break
        else:
            print("Ongeldige keuze.")


def admin_menu():
    wachtwoord = input("Admin-wachtwoord: ")
    if wachtwoord != os.environ.get("ADMIN_WACHTWOORD"):
        print("Verkeerd wachtwoord.")
        return

    while True:
        print("\n=== Admin ===")
        print("1. Atleet toevoegen")
        print("2. Club van atleet wijzigen")
        print("3. Wedstrijd toevoegen")
        print("4. Resultaat toevoegen")
        print("0. Terug")
        keuze = input("Keuze: ").strip()
        if keuze == "1":
            voeg_atleet_toe()
        elif keuze == "2":
            wijzig_club()
        elif keuze == "3":
            voeg_wedstrijd_toe()
        elif keuze == "4":
            voeg_resultaat_toe()
        elif keuze == "0":
            break
        else:
            print("Ongeldige keuze.")


def start_menu():
    while True:
        print("\n=== Atletiek-tool ===")
        print("1. Atleten")
        print("2. Wedstrijden")
        print("3. Resultaten")
        print("4. Admin")
        print("0. Afsluiten")
        keuze = input("Keuze: ").strip()
        if keuze == "1":
            atleten_menu()
        elif keuze == "2":
            wedstrijden_menu()
        elif keuze == "3":
            resultaten_menu()
        elif keuze == "4":
            admin_menu()
        elif keuze == "0":
            print("Tot ziens!")
            break
        else:
            print("Ongeldige keuze.")
            
            
            
            
def exporteer_rapport():
    pad = service.maak_csv_rapport()
    print(f"Rapport opgeslagen in {pad}")
    
    
