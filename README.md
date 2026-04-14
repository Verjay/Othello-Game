# ♟️ Othello Python Masterclass

Bienvenue dans ce projet pédagogique ! L'objectif de ce dépôt est de vous apprendre à structurer un projet Python complet, à créer une interface graphique avec Tkinter, et à développer une Intelligence Artificielle basée sur l'algorithme MinMax.

## 🎯 Ce que vous allez apprendre
- **Architecture MVC** (Séparation entre la logique mathématique et l'interface visuelle).
- **Interface Graphique** avec `Tkinter` (boutons, canvas, événements dynamiques).
- **Algorithmique** : Manipulation de matrices 2D et vérifications directionnelles.
- **Intelligence Artificielle** : Arbres de recherche, algorithme récursif MinMax et élagage Alpha-Bêta.

## 🚀 Comment utiliser ce tutoriel ?

Ce projet est divisé en plusieurs branches Git. Chaque branche représente une étape d'apprentissage avec du code "à trous" (cherchez les commentaires `TODO`). 

1. **Branche `step-1-logique`** : Le moteur du jeu. Vous devrez coder les fonctions permettant d'encadrer et de retourner les pions adverses.
2. **Branche `step-2-interface`** : La vue. Vous devrez lier la logique mathématique à une interface visuelle Tkinter.
3. **Branche `step-3-minimax`** : Le cerveau. Vous implémenterez l'algorithme d'IA pour rendre le bot imbattable.
4. **Branche `main`** : Contient la solution complète, finale et fonctionnelle du jeu.

> **Astuce :** Pour changer d'étape, utilisez la commande `git checkout nom-de-la-branche`.

## 🛠️ Installation et Prérequis

1. Clonez ce dépôt sur votre machine :
   ```bash
   git clone https://github.com/Verjay/Othello-Game
   cd Othello-Game
   ```
2. Installez les dépendances requises (notamment pour la musique VLC) :
   ```bash
   pip install -r requirements.txt
   ```
3. (Si VLC n'est pas installé sur votre machine, téléchargez la version 64bits sur le site officiel de VideoLAN).
4. Lancez le jeu :
   ```bash
   python src/main.py
   ```

---
*Projet réalisé dans le cadre d'une Masterclass Python & IA.*