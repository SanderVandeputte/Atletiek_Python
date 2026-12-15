# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 21:59:22 2026

@author: sande
"""

from dataclasses import dataclass


@dataclass
class Atleet:
    id: int
    voornaam: str
    achternaam: str
    geboortedatum: str
    club: str

    def volledige_naam(self):
        return f"{self.voornaam} {self.achternaam}"


@dataclass
class Wedstrijd:
    id: int
    naam: str
    locatie: str
    datum: str



@dataclass
class Resultaat:
    id: int
    atleet_id: int
    wedstrijd_id: int
    discipline: str   
    prestatie: float  
    eenheid: str      
    
    
@dataclass
class ResultaatInfo:
    id: int
    voornaam: str
    achternaam: str
    wedstrijdnaam: str
    discipline: str
    prestatie: float
    eenheid: str