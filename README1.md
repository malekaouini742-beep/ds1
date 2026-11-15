# Gestion des tâches quotidiennes (console)

Application Python très simple permettant de gérer des tâches quotidiennes dans une interface texte (console). Chaque tâche possède un numéro et un titre. Tout le code se trouve dans un seul fichier : `main.py`.

## Fonctionnalités

- **1 – Ajouter une tâche** : demande le titre, refuse une saisie vide et ajoute la tâche à la liste.
- **2 – Afficher les tâches** : affiche toutes les tâches avec leur numéro, ou un message si la liste est vide.
- **3 – Rechercher une tâche** : demande un mot-clé et affiche les tâches dont le titre le contient.
- **0 – Quitter** : ferme le programme. Toute autre option affiche un message d'erreur.

## Étapes réalisées

1. Création de la liste `taches` pour stocker les tâches (numéro et titre).
2. Écriture des fonctions `afficher_menu()`, `ajouter_tache()`, `afficher_taches()` et `rechercher_tache()`.
3. Création de la boucle `while` principale dans `main()` qui affiche le menu et traite le choix de l'utilisateur.
4. Gestion des erreurs : titre vide, mot-clé vide, liste vide, option de menu invalide.
5. Tests manuels de chaque option du menu.

## Méthode d'exécution

1. Ouvrir le dossier du projet dans VS Code.
2. Ouvrir le fichier `main.py`.
3. Cliquer sur le bouton **« Run Python File »** (le triangle en haut à droite de l'éditeur).
4. Utiliser le menu dans le terminal intégré en saisissant 1, 2, 3 ou 0.
