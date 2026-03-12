class Voiture:

    def __init__(self, immatriculation, marque, modele):
        self.immatriculation = immatriculation
        self.marque = marque
        self.modele = modele

    def afficher_info(self):
        return f"{self.marque} {self.modele} ({self.immatriculation})"

    def __str__(self):
        return self.afficher_info()
    
class Parc:

    def __init__(self, capacite):
        self.capacite = capacite
        self.voitures = []
    
    def entrerVoiture(self, voiture):

        if voiture in self.voitures:
            print("La voiture existe déjà dans le parc")
            return

        if len(self.voitures) >= self.capacite:
            print("Le parc est plein")
            return

        self.voitures.append(voiture)
        print("Voiture ajoutée au parc")

    def sortirVoiture(self, voiture):

        if voiture not in self.voitures:
            print("La voiture n'est pas dans le parc")
            return

        self.voitures.remove(voiture)

        print("Voiture retirée du parc")
        print("Places libres :", self.calculerNbrPlacesLibres())

    def calculerNbrPlacesLibres(self):
        return self.capacite - len(self.voitures)
    
parc = Parc(3)
v1 = Voiture("AA123", "Toyota", "Corolla")
v2 = Voiture("BB456", "Honda", "Civic")
v3 = Voiture("CC789", "Ford", "Focus")
v4 = Voiture("DD111", "BMW", "X5")

parc.entrerVoiture(v1)
parc.entrerVoiture(v2)
parc.entrerVoiture(v3)

parc.sortirVoiture(v2)
