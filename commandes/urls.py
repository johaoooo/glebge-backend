from django.urls import path
from commandes import views

urlpatterns = [
    path('', views.ListeCommandesView.as_view(), name='commandes'),
    path('<int:pk>/', views.DetailCommandeView.as_view(), name='commande-detail'),
    path('creer/', views.CreerCommandeView.as_view(), name='creer-commande'),
    path('<int:commande_id>/confirmer/', views.confirmer_commande, name='confirmer-commande'),
    path('<int:commande_id>/annuler/', views.annuler_commande, name='annuler-commande'),
    path('notifications/', views.mes_notifications, name='notifications'),
    path('notifications/<int:notification_id>/lue/', views.marquer_notification_lue, name='notification-lue'),
]
