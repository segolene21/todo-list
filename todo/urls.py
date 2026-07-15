from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.afficher_tache, name='tache_list'),
    path('ajouter/', views.ajouter_tache, name='tache_create'),
    path('modifier/<int:tache_id>/', views.modifier_tache, name='tache_update'),
    path('supprimer/<int:tache_id>/', views.supprimer_tache, name='tache_delete'),
    path('basculer/<int:tache_id>/', views.basculer_statut, name='tache_toggle_status'),
    path('a-propos/', views.a_propos, name='a_propos'),
    path('deconnexion/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]