import os
import sys
from dotenv import load_dotenv
from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoAuthenticationException,
    NetmikoTimeoutException,
)

load_dotenv(os.path.expanduser("~/.devnet_env"))


class ErreurConnexion(Exception):
    """Erreur de connexion à un équipement, avec un message lisible."""


def _dernier_detail(erreur):
    lignes = [l.strip() for l in str(erreur).splitlines() if l.strip()]
    return lignes[-1] if lignes else "aucun détail"


def se_connecter(equipement, device_type="cisco_ios", utilisateur="USER1"):
    """Ouvre une session SSH vers l'équipement et la retourne.

    equipement  : nom court (ex. "R9") ; sert à trouver HOST_R9, USER1_R9, PASS_USER1_R9
    device_type : type Netmiko (cisco_ios, cisco_nxos, linux, ...)
    utilisateur : préfixe du compte à utiliser (USER1, USER2, ...)
    """
    nom = equipement.upper()
    variables = {
        "host": f"HOST_{nom}",
        "username": f"{utilisateur}_{nom}",
        "password": f"PASS_{utilisateur}_{nom}",
    }

    manquantes = [v for v in variables.values() if v not in os.environ]
    if manquantes:
        raise ErreurConnexion(
            f"[{equipement}] Variables absentes de ~/.devnet_env : {', '.join(manquantes)}"
        )

    params = {"device_type": device_type}
    for cle, variable in variables.items():
        params[cle] = os.environ[variable]
    adresse = params["host"]

    try:
        return ConnectHandler(**params)
    except NetmikoAuthenticationException as erreur:
        raise ErreurConnexion(
            f"[{equipement}] Authentification refusée sur {adresse} : "
            f"vérifier le nom d'utilisateur et le mot de passe."
        ) from erreur
    except NetmikoTimeoutException as erreur:
        raise ErreurConnexion(
            f"[{equipement}] Connexion impossible à {adresse} : équipement injoignable, "
            f"SSH désactivé ou algorithme SSH incompatible. Détail : {_dernier_detail(erreur)}"
        ) from erreur
    except Exception as erreur:
        raise ErreurConnexion(
            f"[{equipement}] Erreur inattendue sur {adresse} : {_dernier_detail(erreur)}"
        ) from erreur


if __name__ == "__main__":
    # Test rapide : python scripts/connexion.py R9
    cible = sys.argv[1] if len(sys.argv) > 1 else "R9"
    try:
        with se_connecter(cible) as session:
            print(f"Connexion réussie : {session.find_prompt()}")
    except ErreurConnexion as erreur:
        print(erreur)