# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 14:35:39 2026

@author: sande
"""

"""import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")         # Leest het .env-bestand naast main.py in

print(os.environ["DB_DATABASE"])
"""



from pathlib import Path
from dotenv import load_dotenv

from ui_layer.menu import start_menu

load_dotenv(Path(__file__).parent / ".env")         # Leest het .env-bestand in; moet vóór de database gebruikt wordt

if __name__ == "__main__":
    start_menu()