# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 17:26:18 2026

@author: sande
"""


from dataclasses import dataclass


@dataclass
class Resultaat:
    id: int
    atleet_id: int
    wedstrijd_id: int
    discipline: str
    prestatie: float
    eenheid: str
