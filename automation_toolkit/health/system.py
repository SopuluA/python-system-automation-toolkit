from automation_toolkit.core.ssh import ssh_run


def get_system_usage(host, user):
    cpu = ssh_run(host, user, "top -bn1 | grep 'Cpu'")
    mem = ssh_run(host, user, "free -h")
    disk = ssh_run(host, user, "df -h /")
    return {"cpu": cpu, "memory": mem, "disk": disk}
