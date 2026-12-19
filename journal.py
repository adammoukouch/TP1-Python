class JournalTaches:
    def __init__(self, nom_fichier="journal.txt"):
        self.nom_fichier = nom_fichier
        self.fichier = None

    def __enter__(self):
        self.fichier = open(self.nom_fichier, "a", encoding="utf-8")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.fichier:
            self.fichier.close()
        self.fichier = None
        return False

    def ajouter_tache(self, description):
        if self.fichier is None:
            raise RuntimeError("Utilisez with")
        self.fichier.write(f"- {description}\n")


with JournalTaches("taches_demo.txt") as journal:
    journal.ajouter_tache("Réviser la POO")
    journal.ajouter_tache("Faire le TP 1")
