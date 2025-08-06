from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
from Compte import Compte

app = FastAPI()

# In-memory database simulée
comptes: Dict[str, Compte] = {}

# Schémas pour les requêtes
class CompteCreate(BaseModel):
    proprietaire: str
    identifiant: str
    solde: float = 0

class Operation(BaseModel):
    identifiant: str
    montant: float

class Transfert(BaseModel):
    source_id: str
    dest_id: str
    montant: float

@app.post("/compte")
def creer_compte(compte: CompteCreate):
    if compte.identifiant in comptes:
        raise HTTPException(status_code=400, detail="Identifiant déjà utilisé")
    comptes[compte.identifiant] = Compte(compte.proprietaire, compte.identifiant, compte.solde)
    return {"message": "Compte créé"}

@app.post("/compte/deposer")
def deposer(op: Operation):
    compte = comptes.get(op.identifiant)
    if not compte:
        raise HTTPException(status_code=404, detail="Compte non trouvé")
    compte.deposer(op.montant)
    return {"message": "Dépôt effectué", "solde": compte.solde}

@app.post("/compte/retirer")
def retirer(op: Operation):
    compte = comptes.get(op.identifiant)
    if not compte:
        raise HTTPException(status_code=404, detail="Compte non trouvé")
    try:
        compte.retirer(op.montant)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"message": "Retrait effectué", "solde": compte.solde}

@app.post("/compte/transferer")
def transferer(transfert: Transfert):
    source = comptes.get(transfert.source_id)
    dest = comptes.get(transfert.dest_id)
    if not source or not dest:
        raise HTTPException(status_code=404, detail="Compte source ou destination introuvable")
    try:
        source.transferer(transfert.montant, dest)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"message": "Transfert effectué"}

@app.get("/compte/{identifiant}")
def get_compte(identifiant: str):
    compte = comptes.get(identifiant)
    if not compte:
        raise HTTPException(status_code=404, detail="Compte non trouvé")
    return {
        "proprietaire": compte.proprietaire,
        "identifiant": compte.identifiant,
        "solde": compte.solde,
        "valid": compte.is_valid(),
        "transactions": [
            {
                "type": t.type_transaction,
                "montant": t.montant,
                "date": t.date,
                "dest": t.compte_dest_id
            } for t in compte.resume_transactions()
        ]
    }
