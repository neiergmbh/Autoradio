import subprocess



def get_paired_devices():
    """Holt die Liste der bereits mit dem Pi gekoppelten Geräte"""
    try:
        raw_output = subprocess.check_output("bluetoothctl devices", shell=True).decode()

        print(f"DEBUG: System sagt:{raw_output}")
        geraete_liste = []

        for zeile in raw_output.splitlines():
            teile = zeile.split(maxsplit=2)

            if len(teile) > 2:
                mac = teile[1]
                name = teile[2]

                info_cmd = f"bluetoothctl info {mac}"
                info_ausgabe = subprocess.check_output(info_cmd, shell=True).decode()

                if "Paired: yes" in info_ausgabe:
                    geraete_liste.append({"name": name, "mac": mac})
                    print(f"Gepaartes Gerät gefunden: {name}")

        return geraete_liste
    except Exception as e:
        print(f"Fehler im Handler:{e}")
        return []
def activate_pairing_mode():
    try:
        commands = [
            "bluetoothctl power on",
            "bluetoothctl discoverable on",
            "bluetoothctl pairable on",
            "bluetoothctl agent NoInputNoOutput",
            "bluetoothctl default-agent"
        ]
        for cmd in commands:
            subprocess.run(cmd, shell=True)
        print("Pairable mode activated")
    except Exception as e:
        print(f"Fehler beim Aktivieren des Pairing-Modus: {e}")

def connect_device(mac_adresse):
    """Connect to a device"""
    try:
        subprocess.run(f"bluetoothctl trust {mac_adresse}", shell=True)
        print(f"Verbinde mit {mac_adresse}...")
        ausgabe = subprocess.check_output(f"bluetoothctl connect {mac_adresse}", shell=True, timeout=20).decode()

        if "Connection successful" in ausgabe:
            return True
        else:
            return False

    except Exception as e:
        print(f"Verbindungsfehler im Handler: {e}")
        return False
def is_connected(mac_adresse):
    try:
        ausgabe = subprocess.check_output(f"bluetoothctl info {mac_adresse}", shell=True).decode()
        if "Connected: yes" in ausgabe:
            return True
        else:
            return False
    except Exception as e:
        print(f"Fehler bei Statusprüfung: {e}")
        return False
def disconnect_all():
    """Disconnect all devices """
    try:
        info = subprocess.check_output("bluetoothctl info", shell=True).decode()

        if "Device" in info:
            mac = info.splitlines()[0].split()[1]
            print(f"Trenne Gerät: {mac}")
            subprocess.run(f"bluetoothctl disconnect {mac}", shell=True)
            return True
    except Exception as e:
        print (f"Fehler beim Trennen: {e}")
    return False



