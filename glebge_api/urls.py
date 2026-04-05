from django.contrib import admin
from django.urls import path, include
from accounts.views import RegisterView, ProfileView, login_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/register/', RegisterView.as_view(), name='register'),
    path('api/auth/login/', login_view, name='login'),
    path('api/auth/profile/', ProfileView.as_view(), name='profile'),
    path('api/produits/', include('produits.urls')),
    path('api/commandes/', include('commandes.urls')),
]
