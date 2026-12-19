class Article:
    def __init__(self, reference, designation, prix_ht, stock):
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock

    def valeur_stock(self):
        return self.prix_ht * self.stock

    def ajouter_stock(self, quantite):
        if quantite < 0:
            raise ValueError("Quantité négative")
        self.stock += quantite

    def __str__(self):
        return f"[{self.reference}] {self.designation} - Stock: {self.stock} - Prix HT: {self.prix_ht:.2f} €"


article = Article("REF-001", "Clavier", 89.99, 10)
print(article.valeur_stock())
article.ajouter_stock(5)
print(article)
