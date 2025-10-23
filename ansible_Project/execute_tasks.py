import yaml
import logging
from ssh_connect import connect
from modules import command, apt, sysctl

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# Ouvrir le fichier YAML en mode lecture
with open("inventory.yml", "r") as file:
    # Charger le contenu du fichier en tant que dictionnaire Python
    config = yaml.safe_load(file)

with open("todos.yml", "r") as file:
    todos = yaml.safe_load(file)

# Afficher le contenu du fichier chargé
print(config)

ssh_user = config['hosts']['webserver']['identifier']['ssh_user']
ssh_port = config['hosts']['webserver']['ssh_port']
ssh_address = config['hosts']['webserver']['ssh_address']
ssh_password = config['hosts']['webserver']['identifier']['ssh_password']

ssh_client = connect(ssh_address, ssh_port, ssh_user, ssh_password)

if ssh_client:
    stdin, stdout, stderr = ssh_client.exec_command("echo 'Hello from SSH!'")
    print("Commande test exécutée : ", stdout.read().decode().strip())

print(f"User : {ssh_user}")
print(f"Port : {ssh_port}")
print(f"Address : {ssh_address}")

for task in todos :
    module = task["module"]
    params = task["params"]

    params["password"] = ssh_password 

    if module == "command":
        command.run(ssh_client, params)
    elif module == "apt":
        apt.run(ssh_client, params)
    elif module == "sysctl":
        sysctl.run(ssh_client, params)

ssh_client.close()       