import subprocess

def get_known_devices():
    try:
        raw_output = subprocess.check_output("bluetoothctl devices", shell=True).decode()

        geraete_liste =[]

        for zeile in raw_output.splitlines():
            teile = zeile.split('',2)

            if len(teile) >2:
                mac_adresse = teile[1]
                name = teile[2]
                geraete_liste.append({"name": name, "mac": mac_adresse})

        return geraete_liste
    except Exception as e:
        print (f"fehler: {e}")
        return []

def connect_device(self, macadresse):
    try:
        cmd = f"bluetoothctl connect {macadresse}"
        ausgabe =subprocess.check_output(cmd, shell=True, timeout=10).decode()

        if "Connection successful" in ausgabe:
            print(f"Erfolg: Verbunden mit {macadresse}")
            return True
        else:
            print (f"Verbindung Fehlgeschlagen: {ausgabe}")
            return False
    except subprocess.TimeoutExpired:
        print("Fehler: Verbindung hat zu lange gedauert.")
        return False
    except Exception as e:
        print(f"Allgemeinerfehler: {e}")
        return False

def trust_device(self, mac_adress):
    try:
        cmd = f"bluetoothctl trust {mac_adress}"
        ausgabe =subprocess.check_output(cmd, shell=True).decode()

        if "trust suceeded" in ausgabe.lower():
            print(f"Gerät {mac_adress} ist nun vertraunswürdig")
            return True
        else:
            return False

    except Exception as e:
        print(f"Fehler bei Trust: {e}")
        return False