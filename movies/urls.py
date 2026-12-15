from django.urls import path

from . import views

urlpatterns = [
    path("movie/<int:movie_id>/", views.movie, name="movie"),
    path("serie/<int:serie_id>/", views.serie, name="serie"),
    path("episodio/<int:episodio_id>/", views.episodio, name="episodio"),
]
