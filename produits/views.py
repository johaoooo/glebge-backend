from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from produits.models import Produit
from rest_framework import serializers

class ProduitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produit
        fields = '__all__'

@api_view(['GET'])
def produit_list(request):
    produits = Produit.objects.filter(est_disponible=True)
    serializer = ProduitSerializer(produits, many=True)
    return Response(serializer.data)
