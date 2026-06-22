import hashlib
import bcrypt
import time
import math
import re
from strength_checker import analyser_mot_de_passe
from hasher import afficher_hashes
from dict_attack import cracker_md5
from wordlist_gen import generer_wordlist

def separateur(titre):
    print(f"\n{'='*55}")
    print(f"  {titre}")
    print(f"{'='*55}")

if __name__ == "__main__":
    print("""
██████╗  █████╗ ███████╗███████╗██╗    ██╗ ██████╗ ██████╗ ██████╗ 
██╔══██╗██╔══██╗██╔════╝██╔════╝██║    ██║██╔═══██╗██╔══██╗██╔══██╗
██████╔╝███████║███████╗███████╗██║ █╗ ██║██║   ██║██████╔╝██║  ██║
██╔═══╝ ██╔══██║╚════██║╚════██║██║███╗██║██║   ██║██╔══██╗██║  ██║
██║     ██║  ██║███████║███████║╚███╔███╔╝╚██████╔╝██║  ██║██████╔╝
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝ ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝ 
    Password Auditor v1.0 — Charles Ondoua | For legal use only
    """)

    # 1. Analyse de force
    separateur("1. ANALYSE DE FORCE")
    mots_de_passe = ["123456", "Charles1998", "Ch@rl3s_S3cur!ty#2024"]
    for mdp in mots_de_passe:
        analyser_mot_de_passe(mdp)

    # 2. Hashage
    separateur("2. HASHAGE")
    afficher_hashes("Charles1998")

    # 3. Génération wordlist
    separateur("3. GÉNÉRATION WORDLIST")
    wordlist = generer_wordlist("Charles", "1998", surnom="Charlie")

    # 4. Attaque dictionnaire
    separateur("4. ATTAQUE DICTIONNAIRE")
    hash_cible = hashlib.md5("Charles1998".encode()).hexdigest()
    print(f"\n  Hash cible (MD5 de 'Charles1998') : {hash_cible}")
    resultat = cracker_md5(hash_cible, list(wordlist))

    # 5. Résumé
    separateur("5. RÉSUMÉ")
    if resultat:
        print(f"\n  ⚠️  Mot de passe cracké : '{resultat}'")
        print(f"  💡 Recommandation : utiliser bcrypt + 16 caractères minimum")
    else:
        print(f"\n  ✅ Mot de passe résistant à l'attaque dictionnaire")
    print(f"\n  Outil : Password Auditor v1.0 — Charles Ondoua")
