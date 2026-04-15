from django.contrib import admin
from .models import *

#Création notre modéle pour administrateur
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('titre', 'auteur', 'date_publication')
    search_fields = ('titre', 'contenu')