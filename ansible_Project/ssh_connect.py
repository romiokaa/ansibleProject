import paramiko

def connect(hostname, port, username, password):
    ssh_client =paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        ssh_client.connect(hostname, port, username, password)
        print(f"Connexion SSH réussie à {hostname}:{port} avec l'utilisateur {username}")
        return ssh_client  
    except paramiko.AuthenticationException:
        print("Échec de l'authentification SSH : vérifie le mot de passe ou l'utilisateur")
    except paramiko.SSHException as e:
        print(f"Erreur SSH : {e}")
    except Exception as e:
        print(f"Erreur inconnue : {e}")