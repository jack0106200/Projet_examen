# surcharge.py

class Paiement:
    # Méthode surchargée avec un paramètre optionnel
    def effectuer_paiement(self, montant, reduction=0):
        montant_final = montant - reduction
        print(f"Paiement de {montant_final} € effectué.")


if __name__ == "__main__":
    p = Paiement()
    p.effectuer_paiement(100)        # Appel sans réduction
    p.effectuer_paiement(100, 20)    # Appel avec réduction
