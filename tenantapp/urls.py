from django.urls import path
from . import views


urlpatterns = [
   path("",views.home_te, name="home_te"),
]