"""Version initiale ANNOTÉE (Travail n° 4) – code fourni par l'énoncé, NE PAS MODIFIER.

Les commentaires « PROBLÈME » signalent les défauts corrigés dans demande.py.
Le détail de chaque transformation est dans REFACTORING.md.
"""


# PROBLÈME 1 – Nom peu explicite : « traiter » quoi ? La fonction ne traite pas un
#              client mais évalue une demande de crédit.
# PROBLÈME 2 – Responsabilités mélangées : validation, calcul, décision et affichage
#              dans une seule fonction.
def traiter_client(nom, montant, duree, revenu):
    # PROBLÈME 3 – if/else imbriqués sur 5 niveaux : difficile à lire et à faire évoluer.
    # PROBLÈME 4 – Arrêt à la première erreur : les autres erreurs ne sont jamais signalées.
    # PROBLÈME 5 – Validation incomplète : None ou "   " ne sont pas refusés.
    if nom == "":
        # PROBLÈME 6 – print() : le résultat n'est pas exploitable par un autre composant
        #              (API, interface web, tests) ; la fonction renvoie toujours None.
        print("Nom invalide")
    else:
        if montant <= 0:
            print("Montant invalide")
        else:
            # PROBLÈME 7 – Pas de durée maximale (60 mois) ni de contrôle d'entier :
            #              120 mois ou 12.5 mois sont acceptés.
            if duree <= 0:
                print("Durée invalide")
            else:
                if revenu <= 0:
                    print("Revenu invalide")
                else:
                    # PROBLÈME 8 – Calcul faux dès qu'il y a des intérêts : montant / duree
                    #              ignore le taux. Duplique en plus calculer_echeance (credit.py).
                    echeance = montant / duree
                    # PROBLÈME 9 – Seuil 0.35 écrit en dur (« nombre magique »).
                    if echeance <= revenu * 0.35:
                        print("Demande acceptable")
                    else:
                        print("Demande non acceptable")


# PROBLÈME 10 – Duplication intégrale de traiter_client : toute évolution (seuil, règle,
#               message) doit être faite deux fois, avec le risque d'en oublier une.
# PROBLÈME 11 – Nom « traiter_client2 » : ne dit rien de la différence avec la première
#               (il n'y en a aucune).
def traiter_client2(nom, montant, duree, revenu):
    if nom == "":
        print("Nom invalide")
    else:
        if montant <= 0:
            print("Montant invalide")
        else:
            if duree <= 0:
                print("Durée invalide")
            else:
                if revenu <= 0:
                    print("Revenu invalide")
                else:
                    echeance = montant / duree
                    if echeance <= revenu * 0.35:
                        print("Demande acceptable")
                    else:
                        print("Demande non acceptable")
