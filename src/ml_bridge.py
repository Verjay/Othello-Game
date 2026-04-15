# src/ml_bridge.py
import os
import torch

from ml_bot.models.fnn_model import OthelloFNN
from ml_bot.models.cnn_model import OthelloCNN
import othello_logic as logic

CHEMIN_FNN = os.path.join(os.path.dirname(__file__), "ml_bot", "fnn_cerveau.pth")
CHEMIN_CNN = os.path.join(os.path.dirname(__file__), "ml_bot", "cnn_cerveau.pth")

ML_DISPONIBLE = False
try:
    # Chargement du Réseau Dense (Niveau 3)
    modele_fnn = OthelloFNN()
    modele_fnn.load_state_dict(torch.load(CHEMIN_FNN, weights_only=True))
    modele_fnn.eval()

    # Chargement du Réseau Convolutif (Niveau 4)
    modele_cnn = OthelloCNN()
    modele_cnn.load_state_dict(torch.load(CHEMIN_CNN, weights_only=True))
    modele_cnn.eval()

    ML_DISPONIBLE = True
    print("🧠 Les deux cerveaux Deep Learning sont chargés !")
except Exception as e:
    print(f"⚠️ Erreur lors du chargement des modèles IA : {e}")
    ML_DISPONIBLE = False

def grille_vers_tenseur(Grille, joueur):
    matrice = []
    joueur_adverse = (joueur + 1) % 2
    for x in range(8):
        ligne = []
        for y in range(8):
            if Grille[x][y] == joueur: ligne.append(1.0)
            elif Grille[x][y] == joueur_adverse: ligne.append(-1.0)
            else: ligne.append(0.0)
        matrice.append(ligne)
    return torch.tensor(matrice, dtype=torch.float32)

def choisir_coup_ml(Grille, joueur, Cases_jouables, type_modele="CNN"):
    if not ML_DISPONIBLE:
        import random
        return random.choice(list(Cases_jouables.keys()))

    meilleur_score = float('-inf')
    meilleurs_coups = []
    
    # On sélectionne le bon cerveau selon la demande
    modele = modele_cnn if type_modele == "CNN" else modele_fnn

    with torch.no_grad():
        for (x, y) in Cases_jouables:
            grille_simulee = logic.initGrille()
            logic.copy_grille(Grille, grille_simulee)
            logic.renversement(grille_simulee, Cases_jouables, x, y, joueur)
            logic.coup(grille_simulee, x - 1, y - 1, joueur)
            
            etat_tenseur = grille_vers_tenseur(grille_simulee, joueur)
            score = modele(etat_tenseur).item()
            
            if score > meilleur_score:
                meilleur_score = score
                meilleurs_coups = [(x, y)]
            elif score == meilleur_score:
                meilleurs_coups.append((x, y))
                
    import random
    return random.choice(meilleurs_coups)