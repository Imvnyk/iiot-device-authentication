
import time

class VanneIndustrielle:
    def __init__(self, proprietaire):
        self.proprietaire = proprietaire
        self.a_actionne = {}
        self.compteur_commandes = {}
        self.historique = []

    def _verifier_proprietaire(self, appelant):
        if appelant != self.proprietaire:
            raise PermissionError("Acces reserve au proprietaire")

    def _enregistrer_evenement(self, appelant, commande):
        self.historique.append((time.time(), appelant, commande))

    def actionner(self, appelant, commande):
        if self.a_actionne.get(appelant):
            raise ValueError("Cet operateur a deja actionne la vanne")

        self.a_actionne[appelant] = True
        self.compteur_commandes[commande] = self.compteur_commandes.get(commande, 0) + 1
        self._enregistrer_evenement(appelant, commande)

        return f"Commande {commande} enregistree pour {appelant}"

    def reinitialiser(self, appelant, operateur_cible):
        self._verifier_proprietaire(appelant)
        self.a_actionne[operateur_cible] = False
        self.compteur_commandes = {}


vanne = VanneIndustrielle("Alice")

print(vanne.actionner("Alice", "ouvrir"))

print(vanne.actionner("Bob", "fermer"))

try:
    print(vanne.actionner("Bob", "ouvrir"))
except ValueError as e:
    print("Erreur :", e)

try:
    vanne.reinitialiser("Bob", "Bob")
except PermissionError as e:
    print("Erreur :", e)

vanne.reinitialiser("Alice", "Bob")
print("Reinitialisation de Bob par Alice reussie")

print("\nHistorique des commandes :")

for date, appelant, commande in vanne.historique:
    date_formatee = time.strftime(
        "%d/%m/%Y %H:%M:%S", time.localtime(date)
    )
    print(date_formatee, "-", appelant, "-", commande)

print("\nNombre de commandes enregistrees :", len(vanne.historique))