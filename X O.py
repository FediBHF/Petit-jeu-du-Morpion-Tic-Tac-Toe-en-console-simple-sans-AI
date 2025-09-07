grille = [[" ", " ", " "],
          [" ", " ", " "],
          [" ", " ", " "]]

joueur = "X"

while True:

    print(grille[0][0], "|", grille[0][1], "|", grille[0][2])
    print("--+---+--")
    print(grille[1][0], "|", grille[1][1], "|", grille[1][2])
    print("--+---+--")
    print(grille[2][0], "|", grille[2][1], "|", grille[2][2])
    
    print("Au tour de", joueur)
    ligne = int(input("Choisir la ligne 0-2 : "))
    colonne = int(input("Choisir la colonne 0-2 : "))
    
    if grille[ligne][colonne] == " ":
        grille[ligne][colonne] = joueur
    else:
        print("Case occupée !")
        continue
    

    if (grille[0][0]==grille[0][1]==grille[0][2]==joueur or
        grille[1][0]==grille[1][1]==grille[1][2]==joueur or
        grille[2][0]==grille[2][1]==grille[2][2]==joueur or
        grille[0][0]==grille[1][0]==grille[2][0]==joueur or
        grille[0][1]==grille[1][1]==grille[2][1]==joueur or
        grille[0][2]==grille[1][2]==grille[2][2]==joueur or
        grille[0][0]==grille[1][1]==grille[2][2]==joueur or
        grille[0][2]==grille[1][1]==grille[2][0]==joueur):
        print("Bravo ! Le joueur", joueur, "a gagné !")
        break
    

    if joueur == "X":
        joueur = "O"
    else:
        joueur = "X"
    

    plein = True
    for l in grille:
        for c in l:
            if c == " ":
                plein = False
    if plein:
        print("Match nul !")
        break
