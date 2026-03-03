from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_page, name='login'),
    path('wallet/', views.wallet_page, name='wallet'),
    path('transactions/', views.transactions_page, name='transactions'),
    path('history/', views.history_page, name='history'),
]