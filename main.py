
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.015, 0.025, 0.06, 1)


class JarvisApp(App):

    def build(self):

        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=25
        )

        self.status = Label(
            text="J.A.R.V.I.S.",
            font_size=38,
            bold=True,
            color=(0, 0.8, 1, 1)
        )

        self.message = Label(
            text="PERSONAL AI ASSISTANT",
            font_size=16,
            color=(0.5, 0.8, 1, 1)
        )

        self.button = Button(
            text="ACTIVATE JARVIS",
            font_size=22,
            background_normal="",
            background_color=(0, 0.3, 0.65, 1)
        )

        self.button.bind(on_press=self.activate)

        layout.add_widget(self.status)
        layout.add_widget(self.message)
        layout.add_widget(self.button)

        return layout

    def activate(self, instance):
        self.status.text = "JARVIS ONLINE"
        self.message.text = "SYSTEMS INITIALIZED"
        self.button.text = "SYSTEM ACTIVATED"


JarvisApp().run()
