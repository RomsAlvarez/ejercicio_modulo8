from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, "Sesión iniciada correctamente.")
            return redirect("/")
        messages.error(request, "Credenciales inválidas.")
    return render(request, "accounts/login.html")

def user_logout(request):
    logout(request)
    messages.success(request, "Sesión cerrada correctamente.")
    return redirect("/login/")

def registro(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/registro.html', {'form': form})