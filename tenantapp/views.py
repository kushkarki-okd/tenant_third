from django.shortcuts import render

# Create your views here.
def home_te(request):
    return render(request, "home_te.html")