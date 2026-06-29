from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create-account/', views.create_account, name='create_account'),
    path('accounts/', views.accounts_list, name='accounts_list'),
    path('account/<int:account_id>/', views.view_account, name='view_account'),
    path('account/<int:account_id>/edit/', views.edit_account, name='edit_account'),
    path('account/<int:account_id>/delete/', views.delete_account, name='delete_account'),
    path('deposit/', views.deposit, name='deposit'),
    path('withdraw/', views.withdraw, name='withdraw'),
    path('balance/<int:account_id>/', views.balance, name='balance'),
    path('transactions/', views.transaction_history, name='transaction_history'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
