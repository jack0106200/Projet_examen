# polymorphisme.py

class Utilisateur:
    def __init__(self, nom):
        self.nom = nom

    def afficher(self):
        print(f"Utilisateur générique : {self.nom}")


class Client(Utilisateur):
    def afficher(self):
        print(f"Client : {self.nom} (accès aux réservations)")


class Administrateur(Utilisateur):
    def afficher(self):
        print(f"Administrateur : {self.nom} (gestion des services)")


if __name__ == "__main__":
    utilisateurs = [Client("Alice"), Administrateur("Bob"), Utilisateur("Charlie")]

    for u in utilisateurs:
        u.afficher()  # Polymorphisme en action
