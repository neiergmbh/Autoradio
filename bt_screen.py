import kivy
from kivy.uix.screenmanager import Screen
from kivy.lang.builder import Builder
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
import bt_handler

Builder.load_string("""
<BTScreen>:
    BoxLayout:
        orientation: 'vertical'
        Label:
            text: "Bluetooth Geräte"
            size_hint_y: 0.2
        ScrollView:    
            BoxLayout:
                id: device_list
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
        
        Button:
            text: "Aktuallisieren"
            size_hint_y: 0.2
            on_release: root.geraete_anzeigen()
    """)


class BTScreen(Screen):
    def __init__(self, **kwargs):
        super(BTScreen, self).__init__(**kwargs)

        self.bt_handler = bt_handler

    def geraete_anzeigen(self):
        liste = self.bt_handler.get_known_devices()
        self.ids.device_list.clear_widgets()

        for geraet in liste:
            btn = Button(
                text= geraet["name"],
                size_hint_y = None,
                height= 60,)

            btn.mac_id = geraet["mac"]
            btn.bind(onrelease = self.verbindung_starten)
            self.ids.device_list.add_widget(btn)

    def verbindung_starten(self, instance):
        ziel_mac = instance.mac_id
        print(f"versuche Verbindung mit {instance.text}({ziel_mac})")

        self.bt_handler.connect_device(ziel_mac)