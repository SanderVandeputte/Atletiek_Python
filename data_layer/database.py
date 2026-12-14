# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 15:11:44 2026

@author: sande
"""

import sqlite3

import config


def connect_db() -> sqlite3.Connection:
    conn = sqlite3.connect(config.DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def create_schema() -> None:
    conn = connect_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS athletes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            birth_date TEXT,
            club TEXT
        );
        CREATE TABLE IF NOT EXISTS competitions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date TEXT NOT NULL,
            location TEXT
        );
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            athlete_id INTEGER NOT NULL REFERENCES athletes(id),
            competition_id INTEGER NOT NULL REFERENCES competitions(id),
            event TEXT NOT NULL,
            mark REAL NOT NULL,
            unit TEXT NOT NULL CHECK (unit IN ('s', 'm'))
        );
    """)
    conn.commit()
    conn.close()
