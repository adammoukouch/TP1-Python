from dataclasses import dataclass, field
from typing import List


@dataclass
class Produit:
    nom: str
    prix: float
    quantite: int = 0
    tags: List[str] = field(default_factory=list)

    def valeur_totale(self):
        return self.prix * self.quantite


produit = Produit("Café", 5.5, 10, ["boisson", "chaud"])
print(produit)
print(produit.valeur_totale())
