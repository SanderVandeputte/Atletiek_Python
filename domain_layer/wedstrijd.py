# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 17:28:07 2026

@author: sande
"""

from dataclasses import dataclass


@dataclass
class Wedstrijd:
    id: int
    naam: str
    datum: str
    locatie: str
