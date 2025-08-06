class Agence:
    def __init__(self):
        self.comptes = []
        self.transactions = []
    
    def ajouter_compte(self, compte):
        if any(c.identifiant == compte.identifiant for c in self.comptes):
            raise ValueError("Identifiant de compte déjà utilisé.")
        if any(c.proprietaire == compte.proprietaire for c in self.comptes):
            raise ValueError("Un propriétaire ne peut avoir qu'un seul compte.")
        self.comptes.append(compte)
    
    def is_valid(self):
        comptes_uniques = len(self.comptes) == len(set(c.identifiant for c in self.comptes))
        proprietaires_uniques = len(self.comptes) == len(set(c.proprietaire for c in self.comptes))
        comptes_valides = all(c.is_valid() for c in self.comptes)
        return comptes_uniques and proprietaires_uniques and comptes_valides
    
    def transaction_at_date(self, date):
        transactions = []
        for compte in self.comptes:
            for transaction in compte.transactions:
                if transaction.date.date() == date.date():  
                    transactions.append(transaction)
        return transactions
    
    self.date_vente = datetime.strptime(date_vente, "%Y-%m-%d")
    

    ##j'aimerais creer une classe cartefidelite qui encapsule le nom d'un client et la liste de ses factures. CETTE classe dispose de méthodes pour ajouter une facture, remettre à zéro l'historique des factures,
    #calculer le niveau de fidelité, retourner la liste des factures entre deux dates données, j'ai une classe fleur et une classe Facture

    ##tester dans facture si une fleur n'est pas dans la liste de la classe fleur du coup mettre des conditions que c'est impossible dans la classe facture fleur non disponible

    #dans ma classe Facture il y a une date de vente et j'aimerais que cette date ne soit pas antérieure à la date de coupe des fleurs il n'y a pas encore de données à inserer

    #le prix d'une facture doit etre égal à la somme des prix des fleurs utilisées à laquelle on ajoute une TVA de 20%