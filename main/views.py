from django.http import HttpResponse
from django.shortcuts import render
from goods.models import Category


def index(request):

    context = {
        "title": "homeeeeeeeeeee",
        "content": "Главная страница магазина ХОМЕ",
    }
    return render(request, "main/index.html", context)


def about(request):
    context = {"title_about": "About page", "content_about": "THIS IS THE ABOUT PAGE"}
    return render(request, "main/about.html", context)
