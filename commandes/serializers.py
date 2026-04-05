from rest_framework import serializers
from commandes.models import Commande, Notification
from produits.models import Produit

class CommandeSerializer(serializers.ModelSerializer):
    produit_nom = serializers.CharField(source='produit.nom', read_only=True)
    agriculteur_nom = serializers.CharField(source='produit.agriculteur.username', read_only=True)
    
    class Meta:
        model = Commande
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at', 'prix_total']

class CreerCommandeSerializer(serializers.ModelSerializer):
    produit_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Commande
        fields = ['produit_id', 'quantite', 'adresse_livraison', 'mode_paiement', 'date_livraison_souhaitee']
    
    def validate(self, data):
        produit_id = data.get('produit_id')
        quantite = data.get('quantite')
        
        try:
            produit = Produit.objects.get(id=produit_id, est_disponible=True)
        except Produit.DoesNotExist:
            raise serializers.ValidationError("Produit non disponible")
        
        if quantite > produit.quantite:
            raise serializers.ValidationError(f"Quantité demandée ({quantite}kg) dépasse le stock ({produit.quantite}kg)")
        
        if quantite < produit.minOrder:
            raise serializers.ValidationError(f"Quantité minimum commandable: {produit.minOrder}kg")
        
        data['produit'] = produit
        data['prix_unitaire'] = produit.prix_unitaire
        data['prix_total'] = quantite * produit.prix_unitaire
        
        return data
    
    def create(self, validated_data):
        validated_data.pop('produit_id')
        return Commande.objects.create(**validated_data)

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
