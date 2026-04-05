from django.db import models
from django.conf import settings

class Commande(models.Model):
    STATUS_CHOICES = (
        ('en_attente', 'En attente de validation'),
        ('confirmee', 'Confirmée - En attente de paiement'),
        ('payee', 'Payée - En attente de livraison'),
        ('livree', 'Livrée - En attente de confirmation'),
        ('terminee', 'Terminée'),
        ('annulee', 'Annulée'),
    )
    
    PAYMENT_STATUS_CHOICES = (
        ('en_attente', 'En attente'),
        ('acompte_bloque', 'Acompte bloqué (escrow)'),
        ('payement_complet', 'Paiement complet'),
        ('rembourse', 'Remboursé'),
    )
    
    acheteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='commandes_acheteur')
    produit = models.ForeignKey('produits.Produit', on_delete=models.CASCADE, related_name='commandes')
    
    quantite = models.DecimalField(max_digits=10, decimal_places=2)
    prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)
    prix_total = models.DecimalField(max_digits=10, decimal_places=2)
    
    adresse_livraison = models.TextField()
    date_livraison_souhaitee = models.DateField(null=True, blank=True)
    
    mode_paiement = models.CharField(max_length=20, choices=[('momo', 'Mobile Money'), ('card', 'Carte bancaire')])
    statut_paiement = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='en_attente')
    montant_acompte = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    statut = models.CharField(max_length=20, choices=STATUS_CHOICES, default='en_attente')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Commande {self.id} - {self.acheteur.username} - {self.produit.nom}"
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Commande"
        verbose_name_plural = "Commandes"


class Notification(models.Model):
    NOTIFICATION_TYPES = (
        ('commande_nouvelle', 'Nouvelle commande'),
        ('commande_confirmee', 'Commande confirmée'),
        ('commande_payee', 'Commande payée'),
        ('commande_livree', 'Commande livrée'),
        ('commande_annulee', 'Commande annulée'),
        ('paiement_recu', 'Paiement reçu'),
        ('livraison_prevue', 'Livraison prévue'),
    )
    
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    type = models.CharField(max_length=30, choices=NOTIFICATION_TYPES)
    titre = models.CharField(max_length=200)
    message = models.TextField()
    est_lu = models.BooleanField(default=False)
    lien = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.titre} - {self.utilisateur.username}"
    
    class Meta:
        ordering = ['-created_at']
