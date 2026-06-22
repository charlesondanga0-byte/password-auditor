import hashlib
import bcrypt

def hasher_md5(password):
    return hashlib.md5(password.encode()).hexdigest()

def hasher_sha1(password):
    return hashlib.sha1(password.encode()).hexdigest()

def hasher_sha256(password):
    return hashlib.sha256(password.encode()).hexdigest()

def hasher_bcrypt(password):
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(password.encode(), salt).decode()

def verifier_bcrypt(password, hash_stocke):
    return bcrypt.checkpw(password.encode(), hash_stocke.encode())

def afficher_hashes(password):
    print(f"\n[*] Hashes pour : {password}")
    print(f"  MD5    : {hasher_md5(password)}")
    print(f"  SHA1   : {hasher_sha1(password)}")
    print(f"  SHA256 : {hasher_sha256(password)}")
    hash_bcrypt = hasher_bcrypt(password)
    print(f"  bcrypt : {hash_bcrypt}")

    # Vérification bcrypt
    valide = verifier_bcrypt(password, hash_bcrypt)
    print(f"  Vérification bcrypt : {'✅ OK' if valide else '❌ ERREUR'}")

    return {
        "md5": hasher_md5(password),
        "sha1": hasher_sha1(password),
        "sha256": hasher_sha256(password),
        "bcrypt": hash_bcrypt
    }

if __name__ == "__main__":
    mots_de_passe = ["123456", "Ch@rl3s_S3cur!ty#2024"]
    for mdp in mots_de_passe:
        afficher_hashes(mdp)
