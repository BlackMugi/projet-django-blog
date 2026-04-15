from django.db import models


#Création notre modéle Article
class Article (models.Model):
  titre = models.CharField(max_length=255)
  contenu = models.TextField()
  date_publication = models.DateTimeField(auto_now_add=True)
  auteur = models.CharField(max_length=100)
  image = models.ImageField(upload_to='articles/', null=True, blank=True)


  def __str__(self):
    return self.titre