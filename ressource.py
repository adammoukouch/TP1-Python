import gc


class Ressource:
    def __init__(self, nom):
        self.nom = nom
        print(f"[INIT] {nom}")

    def utiliser(self):
        print(f"[USE] {self.nom}")

    def __del__(self):
        print(f"[DEL] {self.nom}")


ressource = Ressource("Fichier de données")
ressource.utiliser()
del ressource
gc.collect()
