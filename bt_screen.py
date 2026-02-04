from unicodedata import name

from kivy.uix.screenmanager import Screen
from kivy.lang.builder import Builder
from kivy.uix.button import Button
import bt_handler

Builder.load_string("""
<BTScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: 10
        spacing: 10
        
        Label:
            text: "Gekoppelte Geräte"
            size_hint_y: 0.1
            font_size: '20sp'
                    
        ScrollView:
            size_hint_y: 0.7
            do_scroll_x: False
            do_scroll_y: True
            scroll_type: ['bars', 'content']
            bar_width: 10
            
            BoxLayout:
                id: device_container
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                spacing: 5
                padding: 5
        BoxLayout:
            size_hint_y: 0.2
            spacing:10
            Button:
                text: "Musikbox-Modus"
                on_release: root.start_pairing()
            Button:
                text: "Liste aktuallisieren"
                on_release: root.update_ui()
""")

class BTScreen(Screen):
    def update_ui(self):
        geraete = bt_handler.get_paired_devices()
        self.ids.device_container.clear_widgets()

        for g in geraete:
            verbunden = bt_handler.is_connected(g["mac"])

            btn_text = f"{g['name']} (Verbunden)" if verbunden else g["name"]
            btn_color = (0,0.5,1,1) if verbunden else (0.2, 0.2, 0.2, 1)

            new_btn = Button(
                text=btn_text,
                size_hint_y=None,
                height=80,
                background_color = btn_color)

            new_btn.mac_id = g["mac"]
            new_btn.device_name = g["name"]
            new_btn.bind(on_release=self.verbindung_starten)

            self.ids.device_container.add_widget(new_btn)

    def verbindung_starten(self, instance):
        """Wird aufgerufen, wenn ein Geräte-Butten gedrückt wird"""
        ziel_mac = instance.mac_id
        original_text = instance.device_name

        if bt_handler.is_connected(ziel_mac):
            instance.text=f"{instance.text.replace('(Verbunden)', '')} (Bereits aktiv!)"
            print("Verbindung überschprungen: Gerät ist bereits verbunden")
            return

        instance.text = "Verbinde..."
        
        erfolg = bt_handler.connect_device(ziel_mac)

        if erfolg:
            instance.text = f"{original_text} (Verbunden)"
            instance.background_color = (0,1,0,1)
        else:
            instance.text = f"{original_text} (Fehler)"
            instance.background_color = (1,0,0,1)

    def start_pairing(self):
        bt_handler.activate_pairing_mode()

    def on_leave(self):
        bt_handler.disconnect_all()
        self.ids.device_container.clear_widgets()
        print("Bluetooth-Screen verlassen,verbindung getrennt")
