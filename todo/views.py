from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render, get_object_or_404
from .forms import TacheForm
from .models import Tache

# Create your views here.
#Je vais utiliser les fonctions de vue pour gérer les tâches car elles sont simples et directes pour cette application. Les fonctions de vue sont faciles à comprendre et à maintenir, ce qui est idéal pour une application de gestion de tâches. De plus, elles permettent une flexibilité dans la manipulation des requêtes et des réponses HTTP, ce qui est essentiel pour les opérations CRUD (Créer, Lire, Mettre à jour, Supprimer) que nous allons implémenter.


def connexion(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('tache_list')
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    else:
        form = AuthenticationForm()
    return render(request, 'connexion.html', {'form': form})


def afficher_tache(request):
    taches = Tache.objects.all().order_by('-date_creation')
    return render(request, 'todo/liste_tache.html', {'taches': taches})


def ajouter_tache(request):
    if request.method == 'POST':
        form = TacheForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tache_list')
    else:
        form = TacheForm()
    return render(request, 'todo/ajouter_tache.html', {'form': form})

def modifier_tache(request, tache_id):
    tache = get_object_or_404(Tache, id=tache_id)
    if request.method == 'POST':
        form = TacheForm(request.POST, instance=tache)
        if form.is_valid():
            form.save()
            return redirect('tache_list')
    else:
        form = TacheForm(instance=tache)
    return render(request, 'todo/modifier_tache.html', {'form': form, 'tache': tache})


def supprimer_tache(request, tache_id):
    tache = get_object_or_404(Tache, id=tache_id)
    if request.method == 'POST':
        tache.delete()
        return redirect('tache_list')
    else:
        return render(request, 'todo/supprimer_tache.html', {'tache': tache})


def basculer_statut(request, tache_id):
    tache = get_object_or_404(Tache, id=tache_id)
    if tache.statut == 'A faire':
        tache.statut = 'Terminé'
    else:
        tache.statut = 'A faire'
    tache.save()
    return redirect('tache_list')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('tache_list')
    else:
        form = UserCreationForm()
    return render(request, 'todo/registration/signup.html', {'form': form})


def a_propos(request):
    return render(request, 'todo/a_propos.html')