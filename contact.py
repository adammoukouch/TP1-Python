class Contact:
    def __init__(self, nom, telephone, email):
        self.nom = nom
        self.telephone = telephone
        self.email = email

    @property
    def initiale(self):
        return self.nom[0].upper() if self.nom else ""

    def __repr__(self):
        return f"Contact(nom='{self.nom}', email='{self.email}')"
