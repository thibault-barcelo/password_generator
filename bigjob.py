import random
import hashlib
import pwinput
import json

chiffre = list("0123456789")
minuscule = list("abcdefghijklmnopqrstuvwxyz")
majuscule = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
caractere_speciaux = list("!@#$%^&")
def generateur_mdp():
    mdp = []
    mdp += random.choices(chiffre, k=3)
    mdp += random.choices(minuscule, k=3)
    mdp += random.choices(majuscule, k=3)
    mdp += random.choices(caractere_speciaux, k=3)
    random.shuffle(mdp)
    mdp_de_l_utilisateur = "".join(mdp)
    print (mdp_de_l_utilisateur)
    return mdp_de_l_utilisateur
generateur_mdp()

def ton_mdp():
    choix = input("Voulez-vous utiliser le mot de passe généré ? (oui/non) : ").lower()
    
    if choix == "oui":
        mdp = generateur_mdp()
        hash_mdp = hashlib.sha256(mdp.encode()).hexdigest()
    else:
        while True:
            mdp = pwinput.pwinput("Veuillez taper votre mot de passe : ", mask="*")
            if len(mdp) < 8:
                print("Votre mot de passe doit contenir au moins 8 caracteres")
                continue
            nb_chiffres = 0
            for c in mdp:
                if c in chiffre:
                    nb_chiffres += 1
            nb_minuscules = 0
            for c in mdp:
                if c in minuscule:
                    nb_minuscules += 1
            nb_majuscules = 0
            for c in majuscule:
                if c in majuscule:
                    nb_majuscules += 1
            nb_speciaux = 1
            for c in caractere_speciaux:
                if c in caractere_speciaux:
                    nb_speciaux += 1
            if nb_chiffres < 1:
                print("Votre mot de passe doit contenir au moins un chiffre")
            elif nb_minuscules < 1:
                print("Votre mot de passe doit contenir au moins une lettre minuscule")
            elif nb_majuscules < 1:
                print("Votre mot de passe doit contenir au moins une lettre majuscule")
            elif nb_speciaux < 1:
                print("Votre mot de passe doit contenir au moins un caractère spécial")
            else:
                print("Mot de passe valide")
                break
        mdp_confiration = pwinput.pwinput("Confirmez votre mot de passe : ", mask="*")
    
        if mdp_confiration == mdp:
            hash_mdp = hashlib.sha256(mdp.encode()).hexdigest()
        else:
            print("Les mots de passe sont différents")
            return
        with open("mdp.jsonl", "r") as fichier:
            for ligne in fichier:
                donnees_existantes = json.loads(ligne)
                for entree in donnees_existantes:
                    if entree.get("mot_de_passe_hash") == hash_mdp:
                        print("Mot de passe déjà utilisé")
                        return
        pass

    donnees = []

    nouveau_mdp = {
        "mot_de_passe_hash": hash_mdp
    }
    donnees.append(nouveau_mdp)
    
    with open("mdp.jsonl", "a") as fichier:
        fichier.write(json.dumps(donnees) + '\n')
    print("Votre mot de passe est créé")
    print("Mot de passe sauvegardé !")
    print("Version hachée :", hash_mdp)
ton_mdp()