import subprocess
import platform


# première étape du projet:
# la mise en place du menu

'''
================================
       GESTION DES NOTES
================================

1 - Afficher les notes
2 - Ajouter une note
3 - Supprimer une note
4 - Calculer la moyenne
5 - Afficher la meilleure note
6 - Afficher la moins bonne note
7 - Rechercher une note
8 - Trier les notes
0 - Quitter

Votre choix :
'''

# initialiser la liste des notes
notes = []

while True:

    '''
    Effacement de l'ecran à chaque recharge du menu
    '''
    if platform.system() == "Windows":
        subprocess.run("cls", shell=True)
    else:
        subprocess.run("clear", shell=True)

    # affichage du menu

    print("="*32)
    print("       GESTION DES NOTES")
    print("="*32)
    print()

    print("1 - Afficher les notes")
    print("2 - Ajouter une note")
    print("3 - Supprimer une note")
    print("4 - Calculer la moyenne")
    print("5 - Afficher la meilleure note")
    print("6 - Afficher la moins bonne note")
    print("7 - Rechercher une note")
    print("8 - Trier les notes")
    print("0 - Quitter")
    print()

    # lecture sécurisée du choix
    while True:
        try:
            choix = int(input("Choix : "))
            break
        except ValueError:
            print("Choix invalide, veuillez saisir un nombre entier")

    if choix == 1:
        # afficher la liste des notes
        if len(notes) == 0:
            print("Vous n'avez pas de note dans votre liste")
        else:
            print("les notes sont :")
            for note in notes:
                print(note)

        #Appuyer sur une touche pour retourner au menu
        input("Retour au menu principal")

    elif choix == 2:
        # réaliser une saisie sécurisée de la note
        # la note est un nombre entier compris entre 0 et 20
        while True:
            try:
                note = int(input("Entrez la note à ajouter :"))
                if 0<=note<=20:
                    notes.append(note)
                    print(f"La note {note} a été ajoutée !")
                    break
                else:
                    print("Saisir une valeur entière valide comprise entre 0 et 20")
            except ValueError:
                print("Veuillez saisir une valeur entière comprise entre 0 et 20")

        # Appuyer sur une touche pour retourner au menu
        input("Retour au menu principal")
    elif choix == 3:
        # supprimer une note de la liste
        # il faut entrer la valeur de la note à supprimer
        while True:
            try:
                note = int(input("Entrez la note à supprimer : "))
                # vérifier si la note se trouve dans la liste afin de pouvoir
                # la supprimer
                if note in notes:
                    notes.remove(note)
                    print(f"La note {note} a été supprimée.")
                else:
                    print("Cette note n'existe pas")
                break
            except ValueError:
                print("Veuillez saisir une valeur entière comprise entre 0 et 20")
        # Appuyer sur une touche pour retourner au menu
        input("Retour au menu principal")
    elif choix == 4:
        #calculer la moyenne des notes
        print("Calculer de la moyenne")
        if len(notes) == 0:
            print("Impossible de donner la moyenne, car la liste est vide")
        else:
            total = sum(notes)
            moyenne = total / len(notes)
            print(f"La moyenne des notes est : {moyenne:.2f}")

            # Appuyer sur une touche pour retourner au menu
            input("Retour au menu principal")

    elif choix == 5:
        # rechercher la valeur dans la liste
        # Afficher la meilleure note
        if len(notes) == 0:
            print("Aucune note disponible !")
        else:
            noteMax = max(notes)
            print(f"Meilleure note : {noteMax}")
        # Appuyer sur une touche pour retourner au menu
        input("Retour au menu principal")

    elif choix == 6:
        # Afficher la moins bonne note
        if len(notes) == 0:
            print("Aucune note disponible !")
        else:
            noteMin = min(notes)
            print(f"La moins bonne note : {noteMin}")
        # Appuyer sur une touche pour retourner au menu
        input("Retour au menu principal")

    elif choix == 7:
        # Rechercher une note
        while True:
            try:
                note = int(input("Quelle note recherchez-vous ? "))
                if note in notes:
                    print("La note est présente.")
                else:
                    print("Cette note n'est pas présente.")
                break
            except ValueError:
                print("Veuillez saisir une valeur entière comprise entre 0 et 20")
        # Appuyer sur une touche pour retourner au menu
        input("Retour au menu principal")

    elif choix == 8:
        # trier les notes
        # choisir le mode : 0 décroissant sinon croissant
        if len(notes) >0:
            try:
                mode = int(input("Entrer le mode de tri : (0 pour décroissant) "))
                if mode == 0:
                    sens = True
                else:
                    sens = False
            except ValueError:
                sens = False
            notes.sort(reverse =  sens)
            print(notes)
        else:
            print("Aucune note disponible.")

        # Appuyer sur une touche pour retourner au menu
        input("Retour au menu principal")
    elif choix == 0:
        #quitter l'application
        print("Vous avez quitté l'application.")
        break
    else:
        print("choix incorrect.")










