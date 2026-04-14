# main.py
import tkinter as tk
from functools import partial
import time
import src.othello_logic as logic
import src.othello_ai as ai

try:
    import vlc
    HAS_VLC = True
except Exception as e:
    HAS_VLC = False

# Variables Globales (Jeu en cours)
Grille = logic.initGrille()
auTour = 0
Cases_jouables = logic.get_cases_jouables(Grille, auTour)
Boutons = dict()

# Variables Globales (Tournoi)
niveau_ia = 1
mode_bvb = False      
vitesse_bvb = 2.0     
partie_en_cours = True
victoires_noir = 0    # IA 1 en mode BvB
victoires_blanc = 0   # IA 2 en mode BvB
matchs_joues = 0

def changer_difficulte():
    global niveau_ia
    if niveau_ia == 1:
        niveau_ia = 2
        btn_difficulte.config(text="IA Solo : NIVEAU 2", bg="darkred", fg="white")
    else:
        niveau_ia = 1
        btn_difficulte.config(text="IA Solo : NIVEAU 1", bg="gray", fg="white")

def basculer_mode_bvb():
    global mode_bvb
    mode_bvb = not mode_bvb
    if mode_bvb:
        btn_bvb.config(text="Mode : IA vs IA (ACTIF)", bg="purple", fg="white")
        suivant['text'] = "Le tournoi commence !"
        jouer_tour_bot() 
    else:
        btn_bvb.config(text="Mode : Joueur vs IA", bg="blue", fg="white")
        suivant['text'] = "Mode manuel. A ton tour !"

def basculer_vitesse_bvb():
    global vitesse_bvb
    if vitesse_bvb == 2.0:
        vitesse_bvb = 0.0
        btn_vitesse.config(text="Vitesse BvB : TURBO (0s)", bg="orange")
    else:
        vitesse_bvb = 2.0
        btn_vitesse.config(text="Vitesse BvB : PAUSE (2s)", bg="green")

def relancer_partie():
    """Réinitialise la grille et relance un match"""
    global Grille, auTour, Cases_jouables, partie_en_cours
    
    # 1. On remet tout à zéro
    Grille = logic.initGrille()
    auTour = 0
    Cases_jouables = logic.get_cases_jouables(Grille, auTour)
    partie_en_cours = True
    
    # 2. On met à jour l'affichage
    update_ui()
    suivant['text'] = "Nouvelle partie !"
    
    # 3. Si on est en mode tournoi, on relance la machine !
    if mode_bvb:
        fen.after(1000, jouer_tour_bot)

def update_ui():
    global Boutons, Grille, Cases_jouables
    for i in range(8):
        for j in range(8):
            case = Boutons[(i, j)]
            if Grille[i][j] is None:
                if (i + 1, j + 1) in Cases_jouables and not mode_bvb:
                    case['background'] = "Orange"
                else:
                    case['background'] = "#00492a"
            elif Grille[i][j] == 0:
                case['background'] = "Black"
            elif Grille[i][j] == 1:
                case['background'] = "White"
                
    blanc, noir = logic.score(Grille)
    score_blanc['text'] = "Score Blanc : " + str(blanc)
    score_noir['text'] = "Score Noir : " + str(noir)

def fin_de_partie():
    global partie_en_cours, victoires_noir, victoires_blanc, matchs_joues
    partie_en_cours = False
    matchs_joues += 1
    
    blanc, noir = logic.score(Grille)
    
    # Décompte des scores globaux
    if noir > blanc:
        victoires_noir += 1
        suivant['text'] = f"Fin ! Victoire NOIR ({noir}-{blanc})"
    elif blanc > noir:
        victoires_blanc += 1
        suivant['text'] = f"Fin ! Victoire BLANC ({blanc}-{noir})"
    else:
        suivant['text'] = f"Fin ! Égalité ({blanc}-{noir})"

    # Mise à jour du tableau des scores
    lbl_tournoi_matchs.config(text=f"Matchs terminés : {matchs_joues}")
    lbl_tournoi_noir.config(text=f"Victoires Noir (IA 1) : {victoires_noir}")
    lbl_tournoi_blanc.config(text=f"Victoires Blanc (IA 2) : {victoires_blanc}")

    # Relance automatique si on est en mode BvB
    if mode_bvb:
        suivant['text'] += " - Relance dans 3s..."
        fen.after(3000, relancer_partie)

def verifier_blocage():
    global auTour, Cases_jouables
    if len(Cases_jouables) == 0:
        auTour += 1
        Cases_jouables = logic.get_cases_jouables(Grille, auTour)
        if len(Cases_jouables) == 0:
            fin_de_partie()
            return True
        else:
            suivant['text'] = "Tour passé..."
            fen.after(1000, jouer_tour_bot)
            return True
    return False

def appliquer_coup(x, y):
    global auTour, Cases_jouables
    if not partie_en_cours: return
    
    logic.renversement(Grille, Cases_jouables, x, y, auTour)
    logic.coup(Grille, x - 1, y - 1, auTour % 2)
    logic.afficherGrille(Grille)
    
    auTour += 1
    Cases_jouables = logic.get_cases_jouables(Grille, auTour)
    update_ui()
    
    if not verifier_blocage():
        if mode_bvb:
            fen.after(50, jouer_tour_bot)
        else:
            suivant['text'] = "A ton tour !"

def jouer_tour_bot():
    global Grille, auTour, Cases_jouables, niveau_ia, mode_bvb, vitesse_bvb
    
    if len(Cases_jouables) == 0 or not partie_en_cours:
        return verifier_blocage()

    ia_actuelle = 1 if (mode_bvb and auTour % 2 == 0) else (2 if mode_bvb else niveau_ia)
    
    suivant['text'] = f"L'IA {ia_actuelle} réfléchit..."
    fen.update() 
    
    debut_reflexion = time.time()
    x, y = ai.choisir_meilleur_coup(Grille, auTour, Cases_jouables, ia_actuelle)
    fin_reflexion = time.time()
    
    temps_ecoule = fin_reflexion - debut_reflexion
    attente_restante_ms = max(0, int((vitesse_bvb - temps_ecoule) * 1000))
    
    fen.after(attente_restante_ms, partial(appliquer_coup, x, y))

def recupXY(x, y):
    global Grille, auTour, Cases_jouables
    
    if mode_bvb or not partie_en_cours: return
        
    if (x, y) not in Cases_jouables:
        suivant['text'] = "Erreur, choisir une case valide"
        return
        
    logic.renversement(Grille, Cases_jouables, x, y, auTour)
    logic.coup(Grille, x - 1, y - 1, auTour % 2)
    logic.afficherGrille(Grille)
    
    auTour += 1
    Cases_jouables = logic.get_cases_jouables(Grille, auTour)
    update_ui()
    
    if not verifier_blocage():
        fen.after(50, jouer_tour_bot)

# --- INITIALISATION TKINTER ---
fen = tk.Tk()
fen.title("Othello MVC - v2.0")
fen.config(bg="black")
fen.geometry("1360x720")

C = tk.Canvas(fen, bg="#00492a", width=720, height=720)
C.pack()
C.place(x=320, y=0)

score_blanc = tk.Label(fen, text="Score Blanc : 2", bg='blue', fg='white', font=("Arial", 14))
score_blanc.place(x=20, y=20)
score_noir = tk.Label(fen, text="Score Noir : 2", bg='blue', fg='black', font=("Arial", 14))
score_noir.place(x=1150, y=20)

suivant = tk.Label(fen, text='A ton tour !', font=("Arial", 16))
suivant.place(x=580, y=5)

# --- BOUTONS DE CONTRÔLE ---
btn_difficulte = tk.Button(fen, text="IA Solo : NIVEAU 1", bg="gray", fg="white", font=("Arial", 11), command=changer_difficulte)
btn_difficulte.place(x=20, y=60)

btn_bvb = tk.Button(fen, text="Mode : Joueur vs IA", bg="blue", fg="white", font=("Arial", 11), command=basculer_mode_bvb)
btn_bvb.place(x=20, y=100)

btn_vitesse = tk.Button(fen, text="Vitesse BvB : PAUSE (2s)", bg="green", fg="white", font=("Arial", 11), command=basculer_vitesse_bvb)
btn_vitesse.place(x=20, y=140)

btn_relance = tk.Button(fen, text="Relancer la partie", bg="white", fg="black", font=("Arial", 11), command=relancer_partie)
btn_relance.place(x=20, y=180)

# --- TABLEAU DES SCORES GLOBAUX ---
lbl_tournoi_titre = tk.Label(fen, text="🏆 TOURNOI BOTS 🏆", bg="black", fg="gold", font=("Arial", 14, "bold"))
lbl_tournoi_titre.place(x=20, y=260)

lbl_tournoi_matchs = tk.Label(fen, text="Matchs terminés : 0", bg="black", fg="white", font=("Arial", 12))
lbl_tournoi_matchs.place(x=20, y=290)

lbl_tournoi_noir = tk.Label(fen, text="Victoires Noir (IA 1) : 0", bg="black", fg="gray", font=("Arial", 12))
lbl_tournoi_noir.place(x=20, y=320)

lbl_tournoi_blanc = tk.Label(fen, text="Victoires Blanc (IA 2) : 0", bg="black", fg="white", font=("Arial", 12))
lbl_tournoi_blanc.place(x=20, y=350)

# --- GÉNÉRATION DE LA GRILLE ---
lettre_coord = "ABCDEFGH"
for i in range(8):
    tk.Label(fen, text=lettre_coord[i], bg="black", fg="white", font=("Arial", 12)).place(x=402 + 77 * i, y=15)
    tk.Label(fen, text=str(i + 1), bg="black", fg="white", font=("Arial", 12)).place(x=340, y=77 + 77 * i)

for i in range(8):
    for j in range(8):
        case = tk.Button(fen, bd=10, width=7, height=3, command=partial(recupXY, i + 1, j + 1))
        case.place(x=365 + 80 * j, y=40 + 80 * i)
        Boutons[(i, j)] = case

update_ui()

if HAS_VLC:
    try:
        theme = vlc.MediaPlayer("DJ-Spinall-x-Fireboy-DML-Sere.mp3")
        theme.play()
    except:
        pass

fen.mainloop()