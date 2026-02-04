import subprocess
import os
import signal
import time

class RadioHandler:
    def __init__(self):
        self.process = None
        print("Radio Handler initialisiert")

    def set_frequency(self, mhz):
        self.stop_radio()
        time.sleep(0.3)
        cmd = f"rtl_fm -f {mhz}M -M wfm -s 200k -A fast -r 48000 -E deemp | aplay -r 48000 -f S16_LE"

        try:
            self.process = subprocess.Popen(cmd, shell=True, preexec_fn=os.setsid)
            print(f"Radio auf {mhz} MHz gestartet.")
        except Exception as e:
            print(f"Fehler beim Starten des Radios: {e}")

    def stop_radio(self):
        try:
            subprocess.run("pkill -9 rtl_fm", shell=True)
            subprocess.run("pkill -9 aplay", shell=True)

            if self.process:
                self.process = None

            print("Radio wurde Beendet")

        except Exception as e:
            print(f"Fehler beim Stoppen: {e}")

    def close(self):
        self.stop_radio()


