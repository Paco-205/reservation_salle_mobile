from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"), 
    path("api/salles/", views.liste_salles),
    path("api/reserver/", views.reserver_salle),
]
