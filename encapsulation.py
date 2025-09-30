# encapsulation.py

class Utilisateur:
    def __init__(self, nom, mot_de_passe):
        self.nom = nom
        self.__mot_de_passe = mot_de_passe  # Attribut privé

    # Getter
    def get_mot_de_passe(self):
        return self.__mot_de_passe

    # Setter
    def set_mot_de_passe(self, nouveau):
        self.__mot_de_passe = nouveau


if __name__ == "__main__":
    user = Utilisateur("Alice", "1234")
    print("Mot de passe avant :", user.get_mot_de_passe())

    user.set_mot_de_passe("abcd")
    print("Mot de passe après :", user.get_mot_de_passe())
