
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

message = "Temperature=23.5;Capteur=CAPTEUR-A1".encode()

signature = cle_privee_A.sign(message)

print("\nTest 1 : Message original")

try:
    cle_publique_A.verify(signature, message)
    print("Signature valide")
except Exception:
    print("Signature invalide")

message_modifie = "Temperature=99.9;Capteur=CAPTEUR-A1".encode()

print("\nTest 2 : Message modifie")

try:
    cle_publique_A.verify(signature, message_modifie)
    print("Signature valide")
except Exception:
    print("Signature invalide")