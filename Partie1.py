
from ecdsa import SigningKey, SECP256k1
import hashlib

cle_privee = SigningKey.generate(curve=SECP256k1)
cle_publique = cle_privee.get_verifying_key()

def deriver_identifiant(cle_publique):
    empreinte = hashlib.sha256(cle_publique.to_string()).hexdigest()
    return "CAPTEUR-" + empreinte[-12:]

identifiant = deriver_identifiant(cle_publique)
print("Identifiant dérivé :", identifiant)
