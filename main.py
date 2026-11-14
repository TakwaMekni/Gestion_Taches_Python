
# Application de gestion des tâches

taches = []


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()

    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        numero = len(taches) + 1
        tache = {
            "numero": numero,
            "titre": titre
        }
        taches.append(tache)
        print("Tâche ajoutée avec succès !")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche enregistrée.")
    else:
        print("\n--- LISTE DES TÂCHES ---")
        for tache in taches:
            print(str(tache["numero"]) + ". " + tache["titre"])


def rechercher_tache():
    mot_cle = input("Entrez un mot-clé : ").strip().lower()

    trouve = False

    for tache in taches:
        if mot_cle in tache["titre"].lower():
            print(str(tache["numero"]) + ". " + tache["titre"])
            trouve = True

    if not trouve:
        print("Aucune tâche trouvée.")


# Menu principal
while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()

    elif choix == "2":
        afficher_taches()

    elif choix == "3":
        rechercher_tache()

    elif choix == "0":
        print("Merci d'avoir utilisé notre application !")
        break

    else:
        print("Choix invalide. Veuillez réessayer.")
