import itertools

def generer_wordlist(nom, annee, surnom=""):
    print(f"\n[*] Génération wordlist pour : {nom} {annee}")
    wordlist = set()

    mots_base = [nom, nom.lower(), nom.upper(), nom.capitalize()]
    if surnom:
        mots_base += [surnom, surnom.lower(), surnom.upper()]

    suffixes = [annee, str(int(annee)+1), str(int(annee)-1),
                "!", "@", "#", "123", "1234", "!", "!!"]
    prefixes = ["", "Mr", "The", "@"]
    leet = {"a": "@", "e": "3", "i": "1", "o": "0", "s": "$"}

    # Combinaisons base + suffixe
    for mot in mots_base:
        for suf in suffixes:
            wordlist.add(f"{mot}{suf}")
            wordlist.add(f"{suf}{mot}")

    # Leet speak
    for mot in mots_base:
        leet_mot = mot
        for lettre, rempl in leet.items():
            leet_mot = leet_mot.replace(lettre, rempl)
        wordlist.add(leet_mot)
        for suf in suffixes:
            wordlist.add(f"{leet_mot}{suf}")

    # Avec préfixes
    for pre in prefixes:
        for mot in mots_base:
            wordlist.add(f"{pre}{mot}{annee}")

    wordlist = sorted(wordlist)
    print(f"  {len(wordlist)} mots générés")

    # Sauvegarder
    nom_fichier = f"wordlist_{nom.lower()}.txt"
    with open(nom_fichier, "w") as f:
        f.write("\n".join(wordlist))
    print(f"  Sauvegardé -> {nom_fichier}")

    # Aperçu
    print(f"\n  Aperçu (10 premiers) :")
    for mot in wordlist[:10]:
        print(f"    {mot}")

    return wordlist

if __name__ == "__main__":
    # Exemple : cible nommée "Charles", née en 1998
    wordlist = generer_wordlist("Charles", "1998", surnom="Charlie")
