# Modèle de modification de configuration avec Netmiko.
# Pour un nouveau changement : dupliquer ce fichier, le renommer,
# puis modifier UNIQUEMENT la section RÉGLAGES.

from connexion import se_connecter, ErreurConnexion

# ===== RÉGLAGES (seule partie à modifier) =====
EQUIPEMENTS = ["R6"]                      # liste des routeurs à modifier

COMMANDES_CONFIG = [                      # commandes à appliquer
    "interface Loopback0",
    "description Gestion - Netmiko",
]

COMMANDE_VERIF = "show run interface Loopback0"   # commande de vérification
# ==============================================


def appliquer_config(nom):
    """Applique la configuration sur UN routeur, avec l'état avant et après."""

    # Connexion (se ferme automatiquement à la fin du bloc "with")
    with se_connecter(nom) as connexion:

        # Etat AVANT la modification
        print("--- AVANT ---")
        print(connexion.send_command(COMMANDE_VERIF))

        # Application des commandes de configuration
        connexion.send_config_set(COMMANDES_CONFIG)

        # Etat APRÈS la modification
        print("--- APRÈS ---")
        print(connexion.send_command(COMMANDE_VERIF))

        # Sauvegarde dans la mémoire du routeur (write memory)
        connexion.save_config()
        print(nom, ": configuration sauvegardée")


def main():
    """Fonction principale : confirme, puis traite les routeurs un par un."""

    # 1. On affiche ce qui va se passer
    print("Équipements :", EQUIPEMENTS)
    print("Commandes   :", COMMANDES_CONFIG)

    # 2. On demande confirmation avant de toucher aux équipements
    reponse = input("Appliquer ? (o/n) ")
    if reponse != "o":
        print("Annulé, rien n'a été modifié.")
        return

    # 3. On traite les routeurs un par un
    for nom in EQUIPEMENTS:
        print("\n=====", nom, "=====")
        try:
            appliquer_config(nom)
        # Si la connexion échoue, on affiche notre message et on passe au suivant
        except ErreurConnexion as erreur:
            print(erreur)


# Le script démarre ici
if __name__ == "__main__":
    main()