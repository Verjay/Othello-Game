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
    """
    TODO
    """

def verifG(Grille, x, y, joueur, joueur2):
    """
    TODO 
    """

def verifH(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def verifB(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def verifDH(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def verifGH(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def verifGB(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def verifDB(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

# --- RENVERSEMENTS (Purifiés de Tkinter) ---
def renverseG(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def renverseD(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def renverseH(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def renverseB(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def renverseDH(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def renverseDB(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def renverseGH(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def renverseGB(Grille, x, y, joueur, joueur2):
    """
    TODO
    """

def renversement(Grille, Cases_jouables, x, y, p):
    """
    TODO ÉTAPE 1.1 : Coder la fonction de renversement.
    À partir des directions fournies dans 'Cases_jouables', vous devez 
    appeler les bonnes fonctions 'renverse...' (ex: renverseG, renverseD)
    pour retourner les pions sur la Grille.
    """
    pass

def get_cases_jouables(Grille, p):
    """
    TODO ÉTAPE 1.2 : Trouver toutes les cases où le joueur 'p' peut jouer.
    Parcourez toute la grille. Si une case est vide (None), utilisez les 
    fonctions 'verif...' pour voir si un retournement est possible.
    Retournez un dictionnaire avec les coordonnées en clé, et les directions en valeur.
    """
    cases_j = dict()
    
    # VOTRE CODE ICI
    
    return cases_j