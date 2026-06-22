import re
import math

def calculer_entropie(password):
    charset = 0
    if re.search(r'[a-z]', password): charset += 26
    if re.search(r'[A-Z]', password): charset += 26
    if re.search(r'[0-9]', password): charset += 10
    if re.search(r'[^a-zA-Z0-9]', password): charset += 32
    if charset == 0:
        return 0
    return round(len(password) * math.log2(charset), 2)

def analyser_mot_de_passe(password):
    print(f"\n[*] Analyse de : {'*' * len(password)}")
    print(f"  Longueur      : {len(password)} caractères")

    score = 0
    problemes = []
    points_forts = []

    # Longueur
    if len(password) >= 16:
        score += 3
        points_forts.append("Longueur excellente (16+)")
    elif len(password) >= 12:
        score += 2
        points_forts.append("Bonne longueur (12+)")
    elif len(password) >= 8:
        score += 1
        problemes.append("Longueur minimale — viser 12+ caractères")
    else:
        problemes.append("Trop court — minimum 8 caractères")

    # Complexité
    if re.search(r'[a-z]', password):
        score += 1
        points_forts.append("Contient des minuscules")
    else:
        problemes.append("Aucune minuscule")

    if re.search(r'[A-Z]', password):
        score += 1
        points_forts.append("Contient des majuscules")
    else:
        problemes.append("Aucune majuscule")

    if re.search(r'[0-9]', password):
        score += 1
        points_forts.append("Contient des chiffres")
    else:
        problemes.append("Aucun chiffre")

    if re.search(r'[^a-zA-Z0-9]', password):
        score += 2
        points_forts.append("Contient des caractères spéciaux")
    else:
        problemes.append("Aucun caractère spécial (!@#$...)")

    # Patterns faibles
    if re.search(r'(.)\1{2,}', password):
        score -= 1
        problemes.append("Caractères répétés détectés (aaa, 111...)")

    if re.search(r'(012|123|234|345|456|567|678|789|890|abc|bcd)', password.lower()):
        score -= 1
        problemes.append("Séquence détectée (123, abc...)")

    # Entropie
    entropie = calculer_entropie(password)
    print(f"  Entropie      : {entropie} bits")

    # Niveau
    if score >= 7:
        niveau = "FORT"
        couleur = "✅"
    elif score >= 5:
        niveau = "MOYEN"
        couleur = "⚠️"
    else:
        niveau = "FAIBLE"
        couleur = "❌"

    print(f"  Score         : {score}/8")
    print(f"  Niveau        : {couleur} {niveau}")

    if points_forts:
        print(f"\n  Points forts :")
        for p in points_forts:
            print(f"    ✓ {p}")

    if problemes:
        print(f"\n  Problèmes :")
        for p in problemes:
            print(f"    ✗ {p}")

    return {"score": score, "niveau": niveau, "entropie": entropie}

if __name__ == "__main__":
    mots_de_passe = [
        "123456",
        "password",
        "Charles2024",
        "Ch@rl3s_S3cur!ty#2024"
    ]
    for mdp in mots_de_passe:
        analyser_mot_de_passe(mdp)
