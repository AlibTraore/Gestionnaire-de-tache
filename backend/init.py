import sqlite3
import os


def connectionDB():
    conn = sqlite3.connect('../database/tache.db')
    cursor = conn.cursor()

    with open ('../database/tache.sql' , 'r', encoding='utf-8') as f:
        contenu=f.read()

    cursor.executescript(contenu)

    print("La base de données ecole.db a été créée et remplie avec succès !")
    
    conn.commit()
    conn.close()

connectionDB()