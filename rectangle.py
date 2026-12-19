from validateurs import valider_positif


class Rectangle:
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    @valider_positif(1)
    def aire(self, facteur=1.0):
        return self.largeur * self.hauteur * facteur


rectangle = Rectangle(5, 10)
print(rectangle.aire())
try:
    rectangle.aire(-1)
except ValueError as erreur:
    print(erreur)
