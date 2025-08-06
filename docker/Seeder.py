import pymongo
from pymongo import MongoClient

# Connexion au serveur MongoDB
client = MongoClient(host="mongodb")  # Nom du conteneur MongoDB dans le réseau

# Accès à la base de données "testdb"
db = client["testdb"]

# Accès à la collection "comptes"
col = db["comptes"]

# Insertion d'un compte valide
compte_valide = {
    "proprietaire": "John Doe",
    "identifiant": "12345",
    "solde": 1000,
    "transactions": [
        {"type": "depot", "montant": 500},
        {"type": "retrait", "montant": 200}
    ]
}

# Insertion du compte valide dans la collection
res = col.insert_one(compte_valide)
print(f'Le compte valide {res.inserted_id} a bien été créé')

# Insertion d'un compte avec des données manquantes (entrée non valide)
compte_invalide = {
    "proprietaire": "Jane Doe",
    # "identifiant" manquant
    "solde": 500,
    "transactions": [
        {"type": "depot", "montant": 300}
        # Pas de retrait
    ]
}

# Tentative d'insertion du compte invalide
try:
    res_invalid = col.insert_one(compte_invalide)
    print(f'Le compte invalide {res_invalid.inserted_id} a bien été créé')
except Exception as e:
    print(f"Erreur lors de l'insertion du compte invalide : {e}")

# Affichage de tous les comptes dans la collection
print("Liste des comptes dans la base de données :")
for compte in col.find():
    print(compte)