from django.urls import path
from . import views

urlpatterns = [
    path('wallets/', views.create_wallet, name='create-wallet'),
    path('wallets/<uuid:wallet_uuid>/', views.wallet_detail, name='wallet-detail'),
    path('wallets/<uuid:wallet_uuid>/operation', views.wallet_operation, name='wallet-operation'),
]