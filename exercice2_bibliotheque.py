"""Exercice 2 : bibliothèque avec héritage (avec extensions)."""
import json
from datetime import date


class Document:
    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"{self.titre} ({self.annee})")

    def est_recent(self, limite=5):
        """Extension : publié depuis au plus `limite` années."""
        return date.today().year - self.annee <= limite

    def vers_dict(self):
        """Extension : données sérialisables en JSON."""
        return {"type": type(self).__name__, **vars(self)}


class Livre(Document):
    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")


class Magazine(Document):
    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")


class Bibliotheque:
    TYPES = {"Document": Document, "Livre": Livre, "Magazine": Magazine}

    def __init__(self):
        self.documents = []

    def ajouter(self, document):
        self.documents.append(document)

    def rechercher(self, titre):
        """Documents dont le titre contient le texte cherché (sans tenir compte de la casse)."""
        return [d for d in self.documents if titre.lower() in d.titre.lower()]

    def sauvegarder(self, fichier):
        with open(fichier, "w", encoding="utf-8") as f:
            json.dump([d.vers_dict() for d in self.documents], f, ensure_ascii=False, indent=2)

    @classmethod
    def charger(cls, fichier):
        bibliotheque = cls()
        with open(fichier, encoding="utf-8") as f:
            for donnees in json.load(f):
                classe = cls.TYPES[donnees.pop("type")]
                bibliotheque.ajouter(classe(**donnees))
        return bibliotheque


if __name__ == "__main__":
    docs = [
        Livre("1984", 1949, "George Orwell"),
        Magazine("Science & Vie", 2023, 456),
        Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"),
    ]
    for d in docs:
        d.afficher()

    print("\n--- Extensions ---")
    biblio = Bibliotheque()
    for d in docs:
        biblio.ajouter(d)

    print("Recherche 'prince' :")
    for d in biblio.rechercher("prince"):
        d.afficher()

    print("Documents récents :", [d.titre for d in biblio.documents if d.est_recent()])

    biblio.sauvegarder("bibliotheque.json")
    print("Après rechargement depuis le JSON :")
    for d in Bibliotheque.charger("bibliotheque.json").documents:
        d.afficher()
