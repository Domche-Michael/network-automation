# Automatisation réseau – Netmiko et Ansible

Automatisation de la configuration et de la sauvegarde d'une topologie **OSPF de 10 routeurs Cisco IOS** (émulée dans EVE-NG), en Python avec **Netmiko**, puis avec **Ansible**.
*Network automation on a 10-router Cisco IOS OSPF topology (EVE-NG) with Python/Netmiko, then Ansible.*

## Objectif
Comprendre la différence entre une approche **scriptée** (Python/Netmiko) et une approche **déclarative** (Ansible) en automatisant les mêmes tâches sur le même réseau.

| Partie | Statut |
|---|---|
| [Netmiko](netmiko/ospf_project) | ✅ Fonctionnel |
| [Ansible](ansible) | 🔄 En préparation |

## Scripts Netmiko (`netmiko/ospf_project/scripts`)

| Script | Rôle |
|---|---|
| `connexion.py` | Module commun : connexion SSH, identifiants lus dans un fichier d'environnement, messages d'erreur lisibles (authentification, délai, SSH) |
| `lire_routes.py` | Exécute des commandes `show` sur un routeur |
| `multi_routeurs.py` | Parcourt l'inventaire YAML, exécute les commandes sur chaque routeur et affiche un résumé réussites / échecs |
| `sauvegarde_config.py` | Sauvegarde la configuration de chaque routeur dans un fichier horodaté |
| `modifier_config.py` | Modèle de modification : affiche l'état avant, demande une confirmation, applique, vérifie l'état après, puis sauvegarde |

L'inventaire des équipements est dans `data/devices.yaml`.

## Bonnes pratiques appliquées
- **Aucun secret dans le code** : adresses et identifiants sont lus dans `~/.devnet_env` (voir `.devnet_env.example`), exclu du dépôt.
- **Sauvegardes exclues de Git** : elles peuvent contenir des secrets (`.gitignore`).
- **Confirmation avant modification** et vérification avant / après chaque changement.
- **Gestion des erreurs** : un routeur injoignable n'arrête pas le traitement des autres.

## Utilisation
```bash
cd netmiko/ospf_project
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .devnet_env.example ~/.devnet_env   # puis remplir les vraies valeurs
cd scripts && python connexion.py R1    # test de connexion
python sauvegarde_config.py             # sauvegarde de tous les routeurs
```

## Environnement
Ubuntu · Python 3 · Netmiko 4.8 · PyYAML · EVE-NG (routeurs Cisco IOS) · Git

## Auteur
**Yves Michaël Domche Koudjou** – technicien réseaux et systèmes, Cisco CCNA – objectif : administrateur réseau et cybersécurité
[Portfolio](https://domche-michael.github.io) · [LinkedIn](https://www.linkedin.com/in/yves-michael-domche-koudjou)
