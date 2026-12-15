from pathlib import Path
import yaml
from connexion import se_connecter, ErreurConnexion

FICHIER = Path(__file__).resolve().parent.parent / "data" / "devices.yaml"

commandes = [
    "show run | section interface",
    "write memory",
]

with open(FICHIER) as f:
    inventaire = yaml.safe_load(f)["equipements"]

reussis, echecs = [], []

for equipement in inventaire:
    nom = equipement["nom"]
    print(f"\n##### {nom} #####")
    try:
        with se_connecter(nom, device_type=equipement["device_type"]) as session:
            for cmd in commandes:
                print(f"\n===== {nom} : {cmd} =====")
                print(session.send_command(cmd, read_timeout=30))
        reussis.append(nom)
    except ErreurConnexion as erreur:
        print(erreur)
        echecs.append(nom)

print(f"\nRésumé : {len(reussis)} réussi(s) {reussis}, {len(echecs)} en échec {echecs}")