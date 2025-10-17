from django.urls import path
from . import views


urlpatterns = [
   path("",views.home_sh, name="home_sh"),
]