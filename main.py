import os
os.environ['KIVY_WINDOW'] = 'sdl2'
os.environ['DISPLAY'] = ':0'

import kivy
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.config import Config

Config.set('graphics','fullscreen','auto')
Config.set('graphics', 'show_cursor','0')
Config.set('input', 'mouse', 'mouse,multitouch_on_demand')
from radio_screen import RadioScreen
from bt_screen import BTScreen

from radio_handler import RadioHandler

class AutoradioWidget(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.radio_hw = RadioHandler()
        self.cols = 1

        self.top_grid = GridLayout(size_hint_y=0.2)
        self.top_grid.cols = 4


        self.radio = Button(text="Radio")
        self.radio.bind(on_press=self.radio_press)
        self.bluetooth = Button(text="Bluetooth")
        self.bluetooth.bind(on_press=self.bluetooth_press)
        self.androidauto = Button(text="Android Auto")
        self.androidauto.bind(on_press=self.androidauto_press)
        self.extra = Button(text="Extra Button")
        self.extra.bind(on_press=self.extra_press)




        self.add_widget(self.top_grid)

        self.top_grid.add_widget(self.radio)
        self.top_grid.add_widget(self.bluetooth)
        self.top_grid.add_widget(self.androidauto)
        self.top_grid.add_widget(self.extra)

        self.sm = ScreenManager(size_hint_y=0.8)
        self.add_widget(self.sm)
        self.sm.add_widget(RadioScreen(radio_hardware=self.radio_hw, name="radio_screen"))
        self.sm.add_widget(BTScreen(name="bt_screen"))

    def radio_press(self, instance):
        self.sm.current = "radio_screen"
        self.radio_hw.set_frequency(88.5)
        print("Wechsle zum radio screen")

    def bluetooth_press(self,instance):
        self.radio_hw.stop_radio()
        self.sm.current = "bt_screen"
        print("Wechsle zum bluetooth screen")

    def androidauto_press(self,instance): pass
    def extra_press(self,instance): pass


class AutoradioApp(App):
    def build(self):
        return AutoradioWidget()


if __name__ == '__main__':
    app=AutoradioApp()
    try:
        app.run()
    except KeyboardInterrupt:
        print("Autoradio wird beendet...")

        if hasattr(app, 'root') and not app.root:
            app.root.radio_hw.stop_radio()

        print("Hardware-Ressourcen freigegeben. Tschüss")





