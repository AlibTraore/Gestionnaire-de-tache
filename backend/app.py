import json
import sqlite3
from flask_cors import CORS
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)  # Permet les requêtes depuis votre page HTML

@app.route('/')
def home():
    return app.send_static_file('index.html')

@app.route('/ajouter', methods=['POST'])
def ma_fonction():
    conn=sqlite3.connect('database/tache.db')
    conn.row_factory = sqlite3.Row
    cursor=conn.cursor()
    
    # Récupérer les données JSON envoyées par JS
    donnees = request.get_json()
    nom_tache = donnees.get('champName')
    desc_tache = donnees.get('champDesc')
    
    print(f"J'ai reçu : {nom_tache},{desc_tache}")
    cursor.execute("INSERT INTO tache (nom_tache, description) VALUES (?,?)",(nom_tache,desc_tache))
    conn.commit()
    conn.close()
    # Renvoyer une réponse au format JSON
    return jsonify({ "nom":nom_tache, "description": desc_tache})

@app.route('/afficher',methods= ['GET'])
def afficherTache():
    conn=sqlite3.connect('database/tache.db')
    conn.row_factory = sqlite3.Row
    cursor=conn.cursor()
    data = cursor.execute('SELECT * FROM tache ').fetchall()
    
    resultat=[dict(element) for element in data]
    print(F"ligne:{resultat}")
    conn.close()
    return jsonify(resultat)

    

if __name__ == '__main__':
    # Pour le développement local
    app.run(debug=True)