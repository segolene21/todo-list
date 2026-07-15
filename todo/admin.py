from django.contrib import admin
from .models import Tache


class TacheAdmin(admin.ModelAdmin):
    list_display = ('title', 'statut', 'date_echeance')
    list_filter = ('statut', 'date_echeance')
    readonly_fields = ('date_creation',)


# Register your models here.
admin.site.register(Tache, TacheAdmin)

