from django.shortcuts import render


def login(request):
    context = {"Title": "Вход"}
    return render(request, "users/login.html", context)


def registration(request):
    context = {"Title": "Регистрация"}
    return render(request, "users/registration.html", context)


def profile(request):
    context = {"Title": "Профиль"}
    return render(request, "users/profile.html", context)


def logout(request):
    pass
