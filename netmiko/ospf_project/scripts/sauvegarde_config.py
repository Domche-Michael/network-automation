from datetime import datetime
from pathlib import Path
import yaml
from connexion import se_connecter, ErreurConnexion

RACINE = Path(__file__).resolve().parent.parent
FICHIER = RACINE / "data" / "devices.yaml"
DOSSIER_BACKUPS = RACINE / "backups"

horodatage = datetime.now().strftime("%Y-%m-%d_%H%M")

with open(FICHIER) as f:
    inventaire = yaml.safe_load(f)["equipements"]

reussis, echecs = [], []

for equipement in inventaire:
    nom = equipement["nom"]
    try:
        with se_connecter(nom, device_type=equipement["device_type"]) as session:
            config = session.send_command("show running-config", read_timeout=60)
        chemin = DOSSIER_BACKUPS / f"{nom}_{horodatage}.cfg"
        chemin.write_text(config)
        print(f"{nom} sauvegardé dans {chemin}")
        reussis.append(nom)
    except ErreurConnexion as erreur:
        print(erreur)
        echecs.append(nom)

print(f"\nRésumé : {len(reussis)} réussi(s) {reussis}, {len(echecs)} en échec {echecs}")