# api/views.py

from .models import Categorie, Produit
from .serializers import CategorieSerializer, ProduitSerializer
from rest_framework import viewsets
# Importez ceci pour désactiver temporairement l'authentification/session
from rest_framework.authentication import SessionAuthentication, BasicAuthentication 

class CategorieViewSet(viewsets.ModelViewSet):
    # Désactive l'authentification basée sur la session (qui vérifie le jeton CSRF)
    authentication_classes = [SessionAuthentication, BasicAuthentication] 
    
    # Vous pouvez aussi ajouter ceci si vous rencontrez des problèmes d'autorisation :
    # permission_classes = [AllowAny] 
    
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer
    
    # Note: Votre sérializer de catégorie (CategorieSerializer) doit avoir été corrigé 
    # pour inclure fields = '__all__' si vous ne l'aviez pas fait.


class ProduitViewSet(viewsets.ModelViewSet):
    # Désactive l'authentification basée sur la session (qui vérifie le jeton CSRF)
    authentication_classes = [SessionAuthentication, BasicAuthentication] 
    
    queryset = Produit.objects.all()
    serializer_class = ProduitSerializer

    def get_queryset(self):
        # Assurez-vous que cette méthode est propre
        queryset = Produit.objects.all()
        return queryset