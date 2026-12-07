
import time

class VanneIndustrielle:
    def __init__(self, proprietaire, duree):
        self.proprietaire = proprietaire
        self.a_actionne = {}
        self.compteur_commandes = {}
        self._historique = []
        self.operateurs_autorises = {proprietaire}
        self.debut = time.time()
        self.duree = duree
        self.etat = "fermee"

    def _verifier_proprietaire(self, appelant):
        if appelant != self.proprietaire:
            raise PermissionError("Acces reserve au proprietaire")

    def ajouter_operateur(self, appelant, operateur):
        self._verifier_proprietaire(appelant)
        self.operateurs_autorises.add(operateur)

    def _enregistrer_evenement(self, appelant, commande):
        self._historique.append((time.time(), appelant, commande))

    def actionner(self, appelant, commande):
        if appelant not in self.operateurs_autorises:
            raise PermissionError("Operateur non autorise")

        if time.time() - self.debut >= self.duree:
            raise ValueError("Fenetre temporelle expiree")

        if self.a_actionne.get(appelant):
            raise ValueError("Cet operateur a deja actionne la vanne")

        if commande == "ouvrir":
            self.etat = "ouverte"
        elif commande == "fermer":
            self.etat = "fermee"
        else:
            raise ValueError("Commande invalide")

        self.a_actionne[appelant] = True
        self.compteur_commandes[commande] = self.compteur_commandes.get(commande, 0) + 1
        self._enregistrer_evenement(appelant, commande)

        return f"Commande {commande} enregistree pour {appelant}"

    def reinitialiser(self, appelant, operateur_cible):
        self._verifier_proprietaire(appelant)
        self.a_actionne[operateur_cible] = False
        self.compteur_commandes = {}

    def lire_etat(self):
        return self.etat

    def lire_historique(self, appelant):
        return [
            evenement for evenement in self._historique
            if evenement[1] == appelant
        ]


vanne = VanneIndustrielle("Alice", 5)

vanne.ajouter_operateur("Alice", "Bob")

print("Test 1 : Operateur autorise")
print(vanne.actionner("Bob", "ouvrir"))
print("Etat :", vanne.lire_etat())

print("\nTest 2 : Operateur non autorise")
try:
    vanne.actionner("Charlie", "fermer")
except PermissionError as e:
    print("Erreur :", e)

print("\nTest 3 : Double actionnement")
try:
    vanne.actionner("Bob", "fermer")
except ValueError as e:
    print("Erreur :", e)

print("\nTest 4 : Hors fenetre temporelle")
time.sleep(6)

try:
    vanne.actionner("Alice", "fermer")
except ValueError as e:
    print("Erreur :", e)

print("\nEtat final :", vanne.lire_etat())
print("Historique de Bob :", vanne.lire_historique("Bob"))
print("Historique de Charlie :", vanne.lire_historique("Charlie"))
