import kivy
from kivy.uix.screenmanager import Screen
from kivy.uix.label import Label
from kivy.uix.carousel import Carousel
from kivy.uix.boxlayout import BoxLayout


senderfrequenzen = {"OE3" : 103.0,
                     "U1T" : 94.2,
                    "RadioT" : 94.6,
                    "FM4" :102.5,
                    "Kronehit" : 106.5,
                    "OE1" : 92.5
                    }

class RadioScreen(Screen):
    def __init__(self,radio_hardware, **kwargs):
        self.radio_hw = radio_hardware
        super(RadioScreen, self).__init__(**kwargs)

        self.meine_sender_liste = Carousel(
            direction='right',
            size_hint=(None, None),  # Wir schalten die automatische Größe aus
            size=(400, 300),  # Wir geben eine feste Größe in Pixeln an (passend für Touchscreens)
            pos_hint={'center_x': 0.5, 'center_y': 0.5},  # Genau in die Mitte setzen
            anim_type='in_out_quad',  # Eine weichere "Beschleunigen/Abbremsen" Animation
            anim_move_duration=0.3)

        for name, freq in senderfrequenzen.items():
            layout = BoxLayout(orientation = 'vertical', padding=20, spacing=10)
            layout.add_widget(Label(text = name, font_size= '50sp', bold = True))
            layout.add_widget(Label(text = f"{freq} Mhz", font_size= '30sp', color=(0.7, 0.7, 0.7, 1)))

            layout.frequenz = freq

            self.meine_sender_liste.add_widget(layout)

        self.add_widget(self.meine_sender_liste)
        self.meine_sender_liste.bind(current_slide=self.on_slide_change)
        self.radio_hw.set_frequency(88.5)

    def on_slide_change(self, instance, value):

        try:
            f = value.frequenz
            name = value.children[1].text
            print(f"Hardware-Befehl: Spiele {name} auf {f} MHz")
            self.radio_hw.set_frequency(f)
        except Exception as e:
            print (f"Fehler beim Umschalten: {e}")

    def on_leave(self):
        self.radio_hw.stop_radio()
        print("RadioScreen verlassen: Radio gestoppt")



