# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 10:19:45 2026

@author: sande
"""

from data_layer import database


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