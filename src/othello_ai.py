# othello_ai.py
import random
import src.othello_logic as logic

# --- IA 1 : MATRICE STATIQUE (Niveau Normal) ---
POIDS = [
    [ 100, -20,  10,   5,   5,  10, -20,  100],
    [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
    [  10,  -2,   1,   1,   1,   1,  -2,   10],
    [   5,  -2,   1,   1,   1,   1,  -2,    5],
    [   5,  -2,   1,   1,   1,   1,  -2,    5],
    [  10,  -2,   1,   1,   1,   1,  -2,   10],
    [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
    [ 100, -20,  10,   5,   5,  10, -20,  100]
]

def evaluer_plateau_v1(Grille, joueur_bot):
    score_position = 0
    joueur_adverse = (joueur_bot + 1) % 2
    
    # Évaluation par la matrice
    for x in range(8):
        for y in range(8):
            if Grille[x][y] == joueur_bot: 
                score_position += POIDS[x][y]
            elif Grille[x][y] == joueur_adverse: 
                score_position -= POIDS[x][y]
            
    # Calcul de la mobilité
    mouvements_bot = len(logic.get_cases_jouables(Grille, joueur_bot))
    mouvements_adv = len(logic.get_cases_jouables(Grille, joueur_adverse))
    
    # --- LA NOUVEAUTÉ EST ICI ---
    # On calcule les bords dangereux pour le bot (malus) et pour l'adversaire (bonus)
    stabilites_bords = analyser_bords_dangereux(Grille, joueur_bot, joueur_adverse)
    faiblesses_adverses = analyser_bords_dangereux(Grille, joueur_adverse, joueur_bot)
    # L'IA va adorer si l'adversaire fait l'erreur de jouer sur un bord vulnérable !
    
    return score_position + (mouvements_bot - mouvements_adv) * 10 + stabilites_bords - faiblesses_adverses


# --- IA 2 : HEURISTIQUE DYNAMIQUE (Niveau Difficile) ---
def evaluer_plateau_v2(Grille, joueur_bot):
    """
    Évaluation adaptative : change de stratégie selon le nombre de pions.
    """
    joueur_adverse = (joueur_bot + 1) % 2
    pions_bot = 0
    pions_adv = 0
    
    # Comptage des pions
    for x in range(8):
        for y in range(8):
            if Grille[x][y] == joueur_bot: pions_bot += 1
            elif Grille[x][y] == joueur_adverse: pions_adv += 1
            
    total_pions = pions_bot + pions_adv
    cases_vides = 64 - total_pions

    # 1. PHASE FINALE (Moins de 12 cases vides) : On cherche juste à gagner
    if cases_vides <= 12:
        return (pions_bot - pions_adv) * 1000 # On force l'IA à maximiser ses pions
        
    # 2. DÉBUT ET MILIEU DE PARTIE : On privilégie la matrice et la mobilité
    score_position = 0
    for x in range(8):
        for y in range(8):
            if Grille[x][y] == joueur_bot: score_position += POIDS[x][y]
            elif Grille[x][y] == joueur_adverse: score_position -= POIDS[x][y]
            
    mouvements_bot = len(logic.get_cases_jouables(Grille, joueur_bot))
    mouvements_adv = len(logic.get_cases_jouables(Grille, joueur_adverse))
    
    # En début de partie, réduire les choix de l'adversaire est vital (poids * 20)
    score_mobilite = (mouvements_bot - mouvements_adv) * 20 
    
    return score_position + score_mobilite


# --- ALGORITHME MINIMAX UNIVERSEL ---
def algorithme_minimax(Grille, profondeur, alpha, beta, joueur_actuel, joueur_bot, version_ia):
    if profondeur == 0:
        return evaluer_plateau_v1(Grille, joueur_bot) if version_ia == 1 else evaluer_plateau_v2(Grille, joueur_bot)

    cases_possibles = logic.get_cases_jouables(Grille, joueur_actuel)
    joueur_adverse = (joueur_actuel + 1) % 2

    if len(cases_possibles) == 0:
        if len(logic.get_cases_jouables(Grille, joueur_adverse)) == 0:
            # Fin de partie absolue
            blanc, noir = logic.score(Grille)
            # Donne un score infini si victoire
            score_final = noir - blanc if joueur_bot == 0 else blanc - noir
            return score_final * 10000 
        return algorithme_minimax(Grille, profondeur - 1, alpha, beta, joueur_adverse, joueur_bot, version_ia)

    if joueur_actuel == joueur_bot:
        max_eval = float('-inf')
        for (x, y) in cases_possibles:
            grille_simulee = logic.initGrille()
            logic.copy_grille(Grille, grille_simulee)
            logic.renversement(grille_simulee, cases_possibles, x, y, joueur_actuel)
            logic.coup(grille_simulee, x - 1, y - 1, joueur_actuel % 2)

            eval_courante = algorithme_minimax(grille_simulee, profondeur - 1, alpha, beta, joueur_adverse, joueur_bot, version_ia)
            max_eval = max(max_eval, eval_courante)
            alpha = max(alpha, eval_courante)
            if beta <= alpha: break
        return max_eval
    else:
        min_eval = float('inf')
        for (x, y) in cases_possibles:
            grille_simulee = logic.initGrille()
            logic.copy_grille(Grille, grille_simulee)
            logic.renversement(grille_simulee, cases_possibles, x, y, joueur_actuel)
            logic.coup(grille_simulee, x - 1, y - 1, joueur_actuel % 2)

            eval_courante = algorithme_minimax(grille_simulee, profondeur - 1, alpha, beta, joueur_adverse, joueur_bot, version_ia)
            min_eval = min(min_eval, eval_courante)
            beta = min(beta, eval_courante)
            if beta <= alpha: break
        return min_eval

# --- FONCTION PRINCIPALE APPELÉE PAR LE JEU ---
def choisir_meilleur_coup(Grille, p, Cases_jouables, version_ia):
    meilleur_score = float('-inf')
    meilleurs_coups = []
    
    # L'IA 2 calcule un peu plus loin (5 coups) pour être plus forte, l'IA 1 calcule à 4.
    profondeur_recherche = 4 if version_ia == 1 else 5 
    joueur_bot = p % 2

    for (x, y) in Cases_jouables:
        grille_simulee = logic.initGrille()
        logic.copy_grille(Grille, grille_simulee)
        logic.renversement(grille_simulee, Cases_jouables, x, y, p)
        logic.coup(grille_simulee, x - 1, y - 1, joueur_bot)

        score = algorithme_minimax(grille_simulee, profondeur_recherche - 1, float('-inf'), float('inf'), (p + 1) % 2, joueur_bot, version_ia)

        if score > meilleur_score:
            meilleur_score = score
            meilleurs_coups = [(x, y)] 
        elif score == meilleur_score:
            meilleurs_coups.append((x, y))

    return random.choice(meilleurs_coups)

def analyser_bords_dangereux(Grille, joueur, adversaire):
    """
    Traduit ton idée : Pénalise fortement un pion sur le bord s'il est
    directement collé à un pion adverse sur ce même bord.
    """
    malus = 0
    
    # 1. Bords horizontaux (Ligne du haut x=0, Ligne du bas x=7)
    for x in (0, 7):
        for y in range(1, 7): # On exclut les coins (0 et 7)
            if Grille[x][y] == joueur:
                # Si le voisin de gauche ou de droite est un adversaire
                if Grille[x][y-1] == adversaire or Grille[x][y+1] == adversaire:
                    malus -= 40  # Lourd malus pour le décourager !
                    
    # 2. Bords verticaux (Colonne de gauche y=0, Colonne de droite y=7)
    for y in (0, 7):
        for x in range(1, 7):
            if Grille[x][y] == joueur:
                # Si le voisin du haut ou du bas est un adversaire
                if Grille[x-1][y] == adversaire or Grille[x+1][y] == adversaire:
                    malus -= 40
                    
    return malus