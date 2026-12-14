# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 14:49:42 2026

@author: sande
"""

from service_layer.atleet_service import get_atleet_display_name

def toon_atleet():
    atleet_id = int(input("Atleet ID: "))
    display_name = get_atleet_display_name(atleet_id)
    print(display_name)