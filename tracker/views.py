from django.shortcuts import render
from django.template import loader
from django.http import HttpResponse
from .models import Character

def index(request):
    return render(request, "tracker/index.html")


def battle(request):
    characters = Character.objects.order_by("-name")
    context = {"characters": characters}
    return render(request, "tracker/battle.html", context)
