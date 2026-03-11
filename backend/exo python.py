import json
import sqlite3



conn = sqlite3.connect('tache.db')
cursor = conn.cursor()

def requeteAfficher():
    cursor.execute("SELECT id, nom_tache, description FROM tache")
    resultat = cursor.fetchall()
    for id, name, desc in resultat:
        print(f"{id}_{name} : {desc}")

def requeteAjouter(nom_tache,description):
    cursor.execute("INSERT INTO tache (nom_tache,description) VALUES (?,?)",(nom_tache,description))
    conn.commit()
    print("Tâche ajoutée avec succès !")

def requeteSupprimer(choix_supp) :
    cursor.execute("DELETE FROM tache WHERE id = ?",(choix_supp,))
    conn.commit()
    print("supprimer avec succes")
    

def afficher_tache():
   requeteAfficher()

def ajouter_tache():
    try:
        nom_tache=input("entrez votre tache !")
        description = input("entrer une description")
        requeteAjouter(nom_tache,description)    
    except ValueError:
        print("votre entrez est incorrecte !")
def supprimer_tache():
    try:
        choix_supp=int(input("entrer le numero de la tache a effacer"))
        requeteSupprimer(choix_supp)
    except ValueError:
        print("entrer invalide")
while True:


    print("1.afficher une tache")
    print("2.ajouter une tache")
    print("3.supprimer une tache")
    print("4.sortir")

    try:
        choice=int(input("entrer un nombre"))
        if choice==1:
            afficher_tache() 
        elif choice==2:
            ajouter_tache()
        elif choice==3:
            supprimer_tache()
        elif choice==4:
            break
    except ValueError:
        print("entrer invalide")




