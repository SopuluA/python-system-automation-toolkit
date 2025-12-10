from automation_toolkit.health.system import get_system_usage
from automation_toolkit.alerts.email_alerts import send_email_alert
from automation_toolkit.alerts.sms_alerts import send_sms_via_email

HOST = "192.168.1.20"
USER = "admin"

usage = get_system_usage(HOST, USER)
print(usage)

# Example alert
if "100%" in usage["cpu"]:
    send_email_alert("High CPU Alert", str(usage), "YOUR_EMAIL")
    send_sms_via_email("YOUR_PHONE", "verizon", "High CPU detected!")
