# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 17:30:18 2026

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

    @property
    def volledigeNaam(self):
        return f"{self.voornaam} {self.achternaam}"
