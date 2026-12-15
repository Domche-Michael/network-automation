from connexion import se_connecter, ErreurConnexion

commandes = [
    "show run | section interface Loopback0",
]

try:
    with se_connecter("R6") as session:
        for cmd in commandes:
            print(f"\n===== {cmd} =====")
            print(session.send_command(cmd, read_timeout=30))
except ErreurConnexion as erreur:
    print(erreur)