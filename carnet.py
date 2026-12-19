from contact import Contact


class Carnet:
    def __init__(self):
        self.contacts = []

    def ajouter(self, contact):
        self.contacts.append(contact)

    def chercher(self, nom_partiel):
        return [c for c in self.contacts if nom_partiel.lower() in c.nom.lower()]

    def __len__(self):
        return len(self.contacts)


carnet = Carnet()
contact = Contact("Alice Dupont", "0612345678", "alice@example.com")
carnet.ajouter(contact)
print(contact.initiale)
print(carnet.chercher("ali"))
print(len(carnet))
