from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.db import models
from commandes.models import Commande, Notification
from commandes.serializers import CommandeSerializer, CreerCommandeSerializer, NotificationSerializer
from produits.models import Produit

class ListeCommandesView(generics.ListAPIView):
    serializer_class = CommandeSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'agriculteur':
            # L'agriculteur voit les commandes de ses produits
            return Commande.objects.filter(produit__agriculteur=user)
        else:
            # L'acheteur voit ses propres commandes
            return Commande.objects.filter(acheteur=user)

class DetailCommandeView(generics.RetrieveAPIView):
    serializer_class = CommandeSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'agriculteur':
            return Commande.objects.filter(produit__agriculteur=user)
        return Commande.objects.filter(acheteur=user)

class CreerCommandeView(generics.CreateAPIView):
    serializer_class = CreerCommandeSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        commande = serializer.save(acheteur=self.request.user)
        
        # Créer une notification pour l'agriculteur
        Notification.objects.create(
            utilisateur=commande.produit.agriculteur,
            type='commande_nouvelle',
            titre='Nouvelle commande reçue',
            message=f"{commande.acheteur.username} a commandé {commande.quantite}kg de {commande.produit.nom}",
            lien=f"/commandes/{commande.id}"
        )
        
        return commande

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def confirmer_commande(request, commande_id):
    """L'agriculteur confirme la commande"""
    try:
        commande = Commande.objects.get(id=commande_id, produit__agriculteur=request.user)
        
        if commande.statut != 'en_attente':
            return Response({'error': 'Commande déjà traitée'}, status=status.HTTP_400_BAD_REQUEST)
        
        commande.statut = 'confirmee'
        commande.save()
        
        # Notifier l'acheteur
        Notification.objects.create(
            utilisateur=commande.acheteur,
            type='commande_confirmee',
            titre='Commande confirmée',
            message=f"Votre commande pour {commande.produit.nom} a été confirmée par l'agriculteur",
            lien=f"/commandes/{commande.id}"
        )
        
        return Response({'message': 'Commande confirmée avec succès'})
    except Commande.DoesNotExist:
        return Response({'error': 'Commande non trouvée'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def annuler_commande(request, commande_id):
    """Annuler une commande"""
    try:
        commande = Commande.objects.get(id=commande_id)
        
        # Vérifier les droits
        if commande.acheteur != request.user and commande.produit.agriculteur != request.user:
            return Response({'error': 'Non autorisé'}, status=status.HTTP_403_FORBIDDEN)
        
        if commande.statut not in ['en_attente', 'confirmee']:
            return Response({'error': 'Commande ne peut plus être annulée'}, status=status.HTTP_400_BAD_REQUEST)
        
        commande.statut = 'annulee'
        commande.save()
        
        # Notifier l'autre partie
        autre_utilisateur = commande.produit.agriculteur if commande.acheteur == request.user else commande.acheteur
        Notification.objects.create(
            utilisateur=autre_utilisateur,
            type='commande_annulee',
            titre='Commande annulée',
            message=f"La commande pour {commande.produit.nom} a été annulée",
            lien=f"/commandes/{commande.id}"
        )
        
        return Response({'message': 'Commande annulée'})
    except Commande.DoesNotExist:
        return Response({'error': 'Commande non trouvée'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def mes_notifications(request):
    notifications = Notification.objects.filter(utilisateur=request.user)[:50]
    serializer = NotificationSerializer(notifications, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def marquer_notification_lue(request, notification_id):
    try:
        notification = Notification.objects.get(id=notification_id, utilisateur=request.user)
        notification.est_lu = True
        notification.save()
        return Response({'message': 'Notification marquée comme lue'})
    except Notification.DoesNotExist:
        return Response({'error': 'Notification non trouvée'}, status=status.HTTP_404_NOT_FOUND)
