
taches = [] 


def afficher_menu():
    print()
    print("=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche   2. Afficher   3. Rechercher   0. Quitter")


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return
    numero = len(taches) + 1
    taches.append({"numero": numero, "titre": titre})
    print("Tâche ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche dans la liste.")
        return
    for tache in taches:
        print(f"{tache['numero']}. {tache['titre']}")


def rechercher_tache():
    mot_cle = input("Mot-clé : ").strip().lower()
    if mot_cle == "":
        print("Erreur : le mot-clé ne peut pas être vide.")
        return
    trouvees = 0
    for tache in taches:
        if mot_cle in tache["titre"].lower():
            print(f"{tache['numero']}. {tache['titre']}")
            trouvees += 1
    if trouvees == 0:
        print("Aucune tâche ne correspond à ce mot-clé.")


def main():
    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Erreur : option invalide, choisissez 0, 1, 2 ou 3.")


main()
