from django.db import models
from django.conf import settings

class Produit(models.Model):
    CROP_CHOICES = (
        ('mais', 'Maïs'),
        ('tomate', 'Tomate'),
        ('igname', 'Igname'),
        ('manioc', 'Manioc'),
        ('anacarde', 'Anacarde'),
    )
    
    REGION_CHOICES = (
        ('zou', 'Zou'),
        ('collines', 'Collines'),
        ('borgou', 'Borgou'),
        ('atlantique', 'Atlantique'),
        ('oueme', 'Ouémé'),
    )
    
    agriculteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    nom = models.CharField(max_length=100)
    culture = models.CharField(max_length=50, choices=CROP_CHOICES)
    region = models.CharField(max_length=50, choices=REGION_CHOICES)
    quantite = models.DecimalField(max_digits=10, decimal_places=2)
    unite = models.CharField(max_length=20, default='kg')
    prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)
    date_disponible = models.DateField()
    description = models.TextField(blank=True, null=True)
    min_order = models.IntegerField(default=100, help_text="Quantité minimum commandable")
    est_disponible = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.nom} - {self.culture}"
    
    class Meta:
        ordering = ['-created_at']
