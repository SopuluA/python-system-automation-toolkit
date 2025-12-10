import paramiko


def ssh_run(host, user, cmd):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(host, username=user)

    stdin, stdout, stderr = client.exec_command(cmd)
    output = stdout.read().decode().strip()
    client.close()
    return output
