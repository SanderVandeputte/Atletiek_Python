# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 14:35:39 2026

@author: sande
"""


from pathlib import Path
from dotenv import load_dotenv

from ui_layer.menu import start_menu

load_dotenv(Path(__file__).parent / ".env")

if __name__ == "__main__":
    start_menu()