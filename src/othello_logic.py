# othello_logic.py

def initGrille():
    # Renvoie une grille de départ au format othello
    Grille = [[None for j in range(8)] for k in range(8)]
    (Grille[3][3], Grille[3][4], Grille[4][3], Grille[4][4]) = (1, 0, 0, 1)
    return Grille

def afficherGrille(Grille):
    # Affiche le plateau sur l'interpréteur Python
    print(r"\|1|2|3|4|5|6|7|8|")
    Impress = initGrille()
    for x in range(8):
        for y in range(8):
            if Grille[x][y] is None:
                Impress[x][y] = ("x")
            else:
                Impress[x][y] = (str(Grille[x][y]))
        print(str(x + 1) + "|" + "|".join(Impress[x]) + "|")
    print(' ')

def coup(Grille, x, y, joueur):
    Grille[x][y] = joueur

def score(Grille):
    score_blanc, score_noir = 0, 0
    for x in range(8):
        for y in range(8):
            if Grille[x][y] == 1:
                score_blanc += 1
            elif Grille[x][y] == 0:
                score_noir += 1
    return (score_blanc, score_noir)

def copy_grille(Grille1, Grille2):
    for x in range(len(Grille1)):
        for y in range(len(Grille1[0])):
            Grille2[x][y] = Grille1[x][y]

# --- VÉRIFICATIONS DIRECTIONNELLES ---
def verifD(Grille, x, y, joueur, joueur2):
    caseSurplus = None
    if y != 0: caseSurplus = Grille[x][y - 1] == joueur2
    y += 1
    nextCase = Grille[x][y]
    while y != 7 and nextCase == joueur2:
        y += 1
        nextCase = Grille[x][y]
        if nextCase == joueur:
            return 1, 0
    return 0, 0

def verifG(Grille, x, y, joueur, joueur2):
    caseSurplus = None
    if y != 7: caseSurplus = Grille[x][y + 1] == joueur2
    y = y - 1
    nextCase = Grille[x][y]
    while y != 0 and nextCase == joueur2:
        y -= 1
        nextCase = Grille[x][y]
        if nextCase == joueur:
            return 1, 0
    return 0, 0

def verifH(Grille, x, y, joueur, joueur2):
    caseSurplus = None
    if x != 7: caseSurplus = Grille[x + 1][y] == joueur2
    x -= 1
    nextCase = Grille[x][y]
    while x != 0 and nextCase == joueur2:
        x -= 1
        nextCase = Grille[x][y]
        if nextCase == joueur:
            return 1, 0
    return 0, 0

def verifB(Grille, x, y, joueur, joueur2):
    caseSurplus = None
    if x != 0: caseSurplus = Grille[x - 1][y] == joueur2
    x += 1
    nextCase = Grille[x][y]
    while x != 7 and nextCase == joueur2:
        x += 1
        nextCase = Grille[x][y]
        if nextCase == joueur:
            return 1, 0
    return 0, 0

def verifDH(Grille, x, y, joueur, joueur2):
    caseSurplus = None
    if x != 7 and y != 0: caseSurplus = Grille[x + 1][y - 1] == joueur2
    x -= 1; y += 1
    nextCase = Grille[x][y]
    while y != 7 and x != 0 and nextCase == joueur2:
        x -= 1; y += 1
        nextCase = Grille[x][y]
        if nextCase == joueur:
            return 1, 0
    return 0, 0

def verifGH(Grille, x, y, joueur, joueur2):
    caseSurplus = None
    if x != 7 and y != 7: caseSurplus = Grille[x + 1][y + 1] == joueur2
    x -= 1; y -= 1
    nextCase = Grille[x][y]
    while y != 0 and x != 0 and nextCase == joueur2:
        x -= 1; y -= 1
        nextCase = Grille[x][y]
        if nextCase == joueur:
            return 1, 0
    return 0, 0

def verifGB(Grille, x, y, joueur, joueur2):
    caseSurplus = None
    if x != 0 and y != 7: caseSurplus = Grille[x - 1][y + 1] == joueur2
    x += 1; y -= 1
    nextCase = Grille[x][y]
    while y != 0 and x != 7 and nextCase == joueur2:
        x += 1; y -= 1
        nextCase = Grille[x][y]
        if nextCase == joueur:
            return 1, 0
    return 0, 0

def verifDB(Grille, x, y, joueur, joueur2):
    caseSurplus = None
    if x != 0 and y != 0: caseSurplus = Grille[x - 1][y - 1] == joueur2
    x += 1; y += 1
    nextCase = Grille[x][y]
    while y != 7 and x != 7 and nextCase == joueur2:
        x += 1; y += 1
        nextCase = Grille[x][y]
        if nextCase == joueur:
            return 1, 0
    return 0, 0

# --- RENVERSEMENTS (Purifiés de Tkinter) ---
def renverseG(Grille, x, y, joueur, joueur2):
    y = y - 1
    nextCase = Grille[x][y]
    while y != 0 and nextCase == joueur2:
        Grille[x][y] = joueur
        y -= 1
        nextCase = Grille[x][y]
        if nextCase == joueur: break

def renverseD(Grille, x, y, joueur, joueur2):
    y = y + 1
    nextCase = Grille[x][y]
    while y != 7 and nextCase == joueur2:
        Grille[x][y] = joueur
        y += 1
        nextCase = Grille[x][y]
        if nextCase == joueur: break

def renverseH(Grille, x, y, joueur, joueur2):
    x -= 1
    nextCase = Grille[x][y]
    while x != 0 and nextCase == joueur2:
        Grille[x][y] = joueur
        x -= 1
        nextCase = Grille[x][y]
        if nextCase == joueur: break

def renverseB(Grille, x, y, joueur, joueur2):
    x += 1
    nextCase = Grille[x][y]
    while x != 7 and nextCase == joueur2:
        Grille[x][y] = joueur
        x += 1
        nextCase = Grille[x][y]
        if nextCase == joueur: break

def renverseDH(Grille, x, y, joueur, joueur2):
    y += 1; x -= 1
    nextCase = Grille[x][y]
    while y != 7 and x != 0 and nextCase == joueur2:
        Grille[x][y] = joueur
        y += 1; x -= 1
        nextCase = Grille[x][y]
        if nextCase == joueur: break

def renverseDB(Grille, x, y, joueur, joueur2):
    y += 1; x += 1
    nextCase = Grille[x][y]
    while y != 7 and x != 7 and nextCase == joueur2:
        Grille[x][y] = joueur
        y += 1; x += 1
        nextCase = Grille[x][y]
        if nextCase == joueur: break

def renverseGH(Grille, x, y, joueur, joueur2):
    y -= 1; x -= 1
    nextCase = Grille[x][y]
    while y != 0 and x != 0 and nextCase == joueur2:
        Grille[x][y] = joueur
        y -= 1; x -= 1
        nextCase = Grille[x][y]
        if nextCase == joueur: break

def renverseGB(Grille, x, y, joueur, joueur2):
    y -= 1; x += 1
    nextCase = Grille[x][y]
    while y != 0 and x != 7 and nextCase == joueur2:
        Grille[x][y] = joueur
        y -= 1; x += 1
        nextCase = Grille[x][y]
        if nextCase == joueur: break

def renversement(Grille, Cases_jouables, x, y, p):
    (droite, gauche, haut, bas, dhaut, dbas, ghaut, gbas) = Cases_jouables.get((x, y))
    if gauche: renverseG(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
    if droite: renverseD(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
    if haut: renverseH(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
    if bas: renverseB(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
    if dhaut: renverseDH(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
    if dbas: renverseDB(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
    if ghaut: renverseGH(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
    if gbas: renverseGB(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)

def get_cases_jouables(Grille, p):
    # Purifiée de B.get() et des couleurs Orange
    cases_j = dict()
    for (x, y) in [(x + 1, y + 1) for x in range(8) for y in range(8)]:
        if Grille[x - 1][y - 1] is None:
            droite = gauche = haut = bas = dhaut = dbas = ghaut = gbas = 0
            if y != 1: gauche, _ = verifG(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
            if y != 8: droite, _ = verifD(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
            if x != 1: haut, _ = verifH(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
            if x != 8: bas, _ = verifB(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
            if y != 8 and x != 1: dhaut, _ = verifDH(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
            if y != 8 and x != 8: dbas, _ = verifDB(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
            if y != 1 and x != 1: ghaut, _ = verifGH(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
            if y != 1 and x != 8: gbas, _ = verifGB(Grille, x - 1, y - 1, p % 2, (p + 1) % 2)
            
            if droite + gauche + haut + bas + dhaut + dbas + ghaut + gbas != 0:
                cases_j[(x, y)] = (droite, gauche, haut, bas, dhaut, dbas, ghaut, gbas)
    return cases_j