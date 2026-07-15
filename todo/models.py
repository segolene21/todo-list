from django.db import models

# Create your models here.

class Tache(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_echeance = models.DateTimeField(blank=True, null=True)
    statut = models.CharField(max_length=20, choices=[('A faire', 'A faire'), ('Terminé', 'Terminé')], default='A faire')

    # Méthode pour le modèle qui retourne le titre
    def __str__(self):
        return self.title
    
    
