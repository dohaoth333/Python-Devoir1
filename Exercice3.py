mot_de_passe = ""

while mot_de_passe != "python123":
    mot_de_passe = input("Entrez le mot de passe : ")
    if mot_de_passe != "python123":
        print("Mot de passe incorrect, réessayez.")

print("Mot de passe correct, accès autorisé !")