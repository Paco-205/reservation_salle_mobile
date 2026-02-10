from django.http import JsonResponse
from .models import Salle, Reservation
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
import json


def home(request):
    return HttpResponse("Bienvenue dans le système de réservation de salles !")



def liste_salles(request):
    salles = Salle.objects.all()
    data = []

    for salle in salles:
        data.append({
            "id": salle.id,
            "nom": salle.nom,
            "capacite": salle.capacite,
            "localisation": salle.localisation
        })

    return JsonResponse(data, safe=False)

@csrf_exempt
def reserver_salle(request):
    if request.method == "POST":
        data = json.loads(request.body)

        Reservation.objects.create(
            nom_utilisateur=data["nom_utilisateur"],
            salle_id=data["salle_id"],
            date=data["date"],
            heure_debut=data["heure_debut"],
            heure_fin=data["heure_fin"]
        )

        return JsonResponse({"message": "Réservation enregistrée"})
