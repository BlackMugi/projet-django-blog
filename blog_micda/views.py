from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView 
from .models import *
from django.urls import reverse_lazy

# Creation de la liste de nos articles
class ArticleListView(ListView):
  model = Article
  template_name = 'articles/list_article.html'
  context_object_name = 'articles'
  ordering = ['-date_publication']

# Détail de l'article
class ArticleDetailView(DetailView):
    model = Article
    template_name = 'articles/detail_article.html'
    context_object_name = 'article'

# Creation d'un article
class ArticleCreateView(CreateView):
    model = Article
    template_name = 'articles/create_article.html'
    fields = ['titre', 'contenu', 'auteur', 'image']
    success_url = reverse_lazy('article-list')

# Modification d'article
class ArticleUpdateView(UpdateView):
    model = Article
    template_name = 'articles/update_article.html'
    fields = ['titre', 'contenu', 'auteur', 'image']
    success_url = reverse_lazy('article-list')

# Supprimer un article
class ArticleDeleteView(DeleteView):
    model = Article
    template_name = 'articles/delete_article.html'
    success_url = reverse_lazy('article-list')