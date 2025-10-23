def run(ssh_client, params):
    command = params["command"]
    stdin, stdout, stderr = ssh_client.exec_command(command)
    output = stdout.read().decode()
    error = stderr.read().decode()

    if error:
        print(f"Erreur de l'exécution de la commande : {error}")
    else:
        print(f"Commande exécutée :\n{output}")
