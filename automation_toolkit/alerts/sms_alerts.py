from automation_toolkit.alerts.email_alerts import send_email_alert

CARRIER_GATEWAYS = {
    "verizon": "vtext.com",
    "att": "txt.att.net",
    "tmobile": "tmomail.net",
}


def send_sms_via_email(phone, carrier, message):
    gateway = CARRIER_GATEWAYS[carrier]
    recipient = f"{phone}@{gateway}"
    send_email_alert("Server Alert", message, recipient)
