from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import requests

URL_RESERVER = "http://127.0.0.1:8000/api/reserver/"

class ReservationApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.nom = TextInput(hint_text="Nom utilisateur")
        self.salle_id = TextInput(hint_text="ID de la salle")
        self.date = TextInput(hint_text="Date (YYYY-MM-DD)")
        self.debut = TextInput(hint_text="Heure début (HH:MM)")
        self.fin = TextInput(hint_text="Heure fin (HH:MM)")

        bouton = Button(text="Réserver la salle")
        bouton.bind(on_press=self.reserver)

        self.message = Label(text="")

        layout.add_widget(self.nom)
        layout.add_widget(self.salle_id)
        layout.add_widget(self.date)
        layout.add_widget(self.debut)
        layout.add_widget(self.fin)
        layout.add_widget(bouton)
        layout.add_widget(self.message)

        return layout

    def reserver(self, instance):
        data = {
            "nom_utilisateur": self.nom.text,
            "salle_id": int(self.salle_id.text),
            "date": self.date.text,
            "heure_debut": self.debut.text,
            "heure_fin": self.fin.text
        }

        response = requests.post(URL_RESERVER, json=data)

        if response.status_code == 200:
            self.message.text = "Réservation réussie ✅"
        else:
            self.message.text = "Erreur ❌"


ReservationApp().run()
