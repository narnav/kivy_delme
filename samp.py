from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

# pyinstaller main.py --onefile --windowed
class CounterApp(App):
    def build(self):
        self.count = 0

        layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        self.label = Label(text="Count: 0", font_size=40)

        button = Button(
            text="Increase",
            font_size=30,
            size_hint=(1, 0.4)
        )
        button.bind(on_press=self.increase)

        layout.add_widget(self.label)
        layout.add_widget(button)

        return layout

    def increase(self, instance):
        self.count += 1
        self.label.text = f"Count: {self.count}"


CounterApp().run()
