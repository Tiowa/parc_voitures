class Voiture:

    def __init__(self, immatriculation, marque, modele):
        self.immatriculation = immatriculation
        self.marque = marque
        self.modele = modele

    def afficher_info(self):
        return f"{self.marque} {self.modele} ({self.immatriculation})"

    def __str__(self):
        return self.afficher_info()