import time

def run(ssh_client, params):
    package = params["name"]
    state = params["state"]
    password = params.get("password")

    if state == "present":
        cmd = f"sudo apt-get install -y {package}"
    elif state == "absent":
        cmd = f"sudo apt-get remove -y {package}"
    else:
        print(f"State inconnu : {state}")
        return

    stdin, stdout, stderr = ssh_client.exec_command(cmd, get_pty=True)

    if password:
        time.sleep(1)
        stdin.write(password + "\n")
        stdin.flush()

    output = stdout.read().decode()
    error = stderr.read().decode()

    if error:
        print(f"Erreur : {error}")
    else:
        print(f"Paquet '{package}' {state} avec succès !")
