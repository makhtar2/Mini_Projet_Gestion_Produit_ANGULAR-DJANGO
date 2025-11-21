# api/serializers.py

from rest_framework import serializers
from .models import Categorie, Produit

class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = '__all__'

class ProduitSerializer(serializers.ModelSerializer):
    
    # 1. Champ pour la LECTURE (GET) : Affiche l'objet catégorie complet
    categorie_detail = CategorieSerializer(source='categorie', read_only=True) 

    # 2. Champ pour l'ÉCRITURE (POST/PUT) : Accepte l'ID entier (number)
    # Ce champ sera utilisé lors de la validation et de l'enregistrement.
    categorie = serializers.PrimaryKeyRelatedField(
        queryset=Categorie.objects.all(), 
        write_only=True # Indique que ce champ n'est utilisé que pour l'écriture
    )

    class Meta:
        model = Produit
        # Nous incluons 'categorie' pour l'écriture et 'categorie_detail' pour la lecture.
        fields = ['id', 'nom', 'prix', 'categorie', 'categorie_detail'] 
        # Ou fields = '__all__' si vous préférez, mais assurez-vous que les deux champs sont gérés.