class Convertisseur:
    taux_eur_dh = 10.9

    @staticmethod
    def vers_dh(euros):
        return euros * Convertisseur.taux_eur_dh

    @classmethod
    def changer_taux(cls, nouveau_taux):
        if nouveau_taux <= 0:
            raise ValueError("Le taux doit être positif")
        cls.taux_eur_dh = nouveau_taux

    @classmethod
    def depuis_dh(cls, dirhams):
        return dirhams / cls.taux_eur_dh


print(Convertisseur.vers_dh(100))
Convertisseur.changer_taux(11)
print(Convertisseur.depuis_dh(110))
