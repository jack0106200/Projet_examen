# heritage.py

class Utilisateur:
    def __init__(self, nom, email):
        self.nom = nom
        self.email = email

    def afficher(self):
        print(f"Utilisateur : {self.nom}, Email : {self.email}")


# Classe fille Client
class Client(Utilisateur):
    def reserver_service(self, service):
        print(f"{self.nom} a réservé le service : {service}")


# Classe fille Administrateur
class Administrateur(Utilisateur):
    def ajouter_service(self, service):
        print(f"{self.nom} a ajouté le service : {service}")


# Exemple d’utilisation
if __name__ == "__main__":
    client = Client("Alice", "alice@mail.com")
    admin = Administrateur("Bob", "bob@mail.com")

    client.reserver_service("Chambre d'hôtel")
    admin.ajouter_service("Salle de conférence")
