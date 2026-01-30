from django.shortcuts import render
from django.http import HttpResponse

def word_view(request):
    if request.method == "GET":
        return HttpResponse("Не убив в себе лень, мечту не достичь")
