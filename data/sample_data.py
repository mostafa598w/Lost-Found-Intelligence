"""Deterministic demo records for classroom walkthrough."""
from database.db import create_report, list_reports

LOST = [
 ("Blue iPhone 13","Mobile Phone","Blue","Apple","Clear case with small star sticker","Main Library","2026-11-20","","demo@example.com"),
 ("ThinkPad X1","Laptop","Black","Lenovo","Red mark near left hinge","Engineering Building","2026-11-21","","demo@example.com"),
 ("Brown card wallet","Wallet","Brown","Leather","Contains a blue transit card","Cafeteria","2026-11-22","","demo@example.com"),
 ("Canvas backpack","Bag","Green","Eastpak","White flower pin on front","Main Library","2026-11-23","","demo@example.com"),
 ("Three silver keys","Keys","Silver","Unknown","Round blue plastic key tag","Parking Gate","2026-11-24","","demo@example.com"),
 ("Silver wristwatch","Watch","Silver","Casio","Black face and worn strap","Sports Center","2026-11-25","","demo@example.com"),
 ("Black tablet","Tablet","Black","Samsung","Small crack in top right corner","Science Hall","2026-11-26","","demo@example.com"),
 ("Navy jacket","Clothing","Navy","Nike","White initials inside collar","Sports Center","2026-11-27","","demo@example.com"),
 ("Student ID folder","Document","Red","Unknown","Contains two printed lecture notes","Engineering Building","2026-11-28","","demo@example.com"),
 ("Compact camera","Camera","Black","Canon","Wrist strap attached","Main Library","2026-11-29","","demo@example.com"),
]
FOUND = [
 ("Apple phone in blue case","Mobile Phone","Blue","Apple","Clear case, tiny star sticker on back","Main Library","2026-11-20","","finder@example.com"),
 ("Lenovo laptop","Laptop","Black","Lenovo","Red scuff by left hinge","Engineering Building","2026-11-21","","finder@example.com"),
 ("Leather wallet","Wallet","Brown","Leather","Blue transit card in pocket","Cafeteria","2026-11-23","","finder@example.com"),
 ("Green backpack","Bag","Green","Eastpak","White flower pin attached","Main Library","2026-11-23","","finder@example.com"),
 ("Key ring","Keys","Silver","Unknown","Three keys and round blue tag","Parking Gate","2026-11-24","","finder@example.com"),
 ("Casio watch","Watch","Silver","Casio","Black face, worn strap","Sports Center","2026-11-25","","finder@example.com"),
 ("Samsung tablet","Tablet","Black","Samsung","Crack at upper right","Science Hall","2026-11-26","","finder@example.com"),
 ("Dark blue jacket","Clothing","Navy","Nike","Initials inside neckline","Sports Center","2026-11-27","","finder@example.com"),
 ("Red document folder","Document","Red","Unknown","Two lecture printouts inside","Engineering Building","2026-11-28","","finder@example.com"),
 ("Canon compact camera","Camera","Black","Canon","Wrist strap attached","Main Library","2026-11-29","","finder@example.com"),
]

def seed_demo():
    """Insert fixture set once when report tables are empty."""
    if list_reports(): return 0
    for record in LOST: create_report("lost",dict(zip(("item_name","category","color","brand","description","location","report_date","serial_number","contact"),record)))
    for record in FOUND: create_report("found",dict(zip(("item_name","category","color","brand","description","location","report_date","serial_number","contact"),record)))
    return len(LOST)+len(FOUND)
