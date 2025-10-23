def run(ssh_client, params):
    attribute = params["attribute"]
    value = params["value"]
    permanent = params.get("permanent", False)

    cmd = f"sudo sysctl -w {attribute}={value}"
    ssh_client.exec_command(cmd)

    if permanent:
        ssh_client.exec_command(f'echo "{attribute}={value}" | sudo tee -a /etc/sysctl.conf')

    print(f"Paramètre '{attribute}' = {value} (permanent={permanent})")
