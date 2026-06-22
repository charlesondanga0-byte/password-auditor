import hashlib
import time

def cracker_md5(hash_cible, wordlist):
    print(f"\n[*] Attaque dictionnaire sur : {hash_cible}")
    print(f"[*] Wordlist : {len(wordlist)} mots")
    debut = time.time()

    for i, mot in enumerate(wordlist):
        mot = mot.strip()
        if hashlib.md5(mot.encode()).hexdigest() == hash_cible:
            duree = time.time() - debut
            print(f"  [TROUVÉ] '{mot}' après {i+1} tentatives en {duree:.3f}s")
            return mot

    print(f"  [ÉCHEC] Mot de passe non trouvé dans la wordlist")
    return None

def cracker_sha256(hash_cible, wordlist):
    print(f"\n[*] Attaque SHA256 sur : {hash_cible[:30]}...")
    debut = time.time()

    for i, mot in enumerate(wordlist):
        mot = mot.strip()
        if hashlib.sha256(mot.encode()).hexdigest() == hash_cible:
            duree = time.time() - debut
            print(f"  [TROUVÉ] '{mot}' après {i+1} tentatives en {duree:.3f}s")
            return mot

    print(f"  [ÉCHEC] Mot de passe non trouvé")
    return None

# Wordlist simulée (top mots de passe les plus utilisés)
wordlist = [
    "123456", "password", "123456789", "12345678", "12345",
    "1234567", "qwerty", "abc123", "football", "monkey",
    "letmein", "shadow", "master", "dragon", "passw0rd",
    "baseball", "iloveyou", "trustno1", "sunshine", "princess",
    "welcome", "admin", "login", "hello", "charlie",
    "donald", "password1", "qwerty123", "superman", "batman"
]

# Hashes à cracker
hashes_md5 = {
    "e10adc3949ba59abbe56e057f20f883e": "hash de '123456'",
    "5f4dcc3b5aa765d61d8327deb882cf99": "hash de 'password'",
    "0d107d09f5bbe40cade3de5c71e9e9b7": "hash de 'letmein'",
}

hashes_sha256 = {
    "8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92": "hash de '123456'",
}

print("=" * 55)
print("  ATTAQUE PAR DICTIONNAIRE — Password Auditor")
print("=" * 55)

for hash_val, description in hashes_md5.items():
    print(f"\n  Cible : {description}")
    cracker_md5(hash_val, wordlist)

for hash_val, description in hashes_sha256.items():
    print(f"\n  Cible : {description}")
    cracker_sha256(hash_val, wordlist)
