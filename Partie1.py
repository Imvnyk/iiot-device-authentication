
from ecdsa import SigningKey, SECP256k1
import hashlib

def deriver_identifiant(cle_publique):
    empreinte = hashlib.sha256(cle_publique.to_string()).hexdigest()
    return "CAPTEUR-" + empreinte[-12:]


cle_privee_A = SigningKey.generate(curve=SECP256k1)
cle_publique_A = cle_privee_A.get_verifying_key()

cle_privee_B = SigningKey.generate(curve=SECP256k1)
cle_publique_B = cle_privee_B.get_verifying_key()

identifiant_A = deriver_identifiant(cle_publique_A)
identifiant_B = deriver_identifiant(cle_publique_B)

print("Capteur A :", identifiant_A)
print("Passerelle B :", identifiant_B)
