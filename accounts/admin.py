from django.contrib import admin
from .models import Account, Transaction


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ['account_number', 'account_holder_name', 'email', 'phone_number', 'account_type', 'balance', 'created_date']
    list_filter = ['account_type', 'created_date']
    search_fields = ['account_number', 'account_holder_name', 'email', 'phone_number']
    ordering = ['-created_date']
    readonly_fields = ['created_date']
    list_per_page = 25

    fieldsets = (
        ('Account Information', {
            'fields': ('account_number', 'account_holder_name', 'account_type')
        }),
        ('Contact Details', {
            'fields': ('email', 'phone_number', 'address')
        }),
        ('Financial Information', {
            'fields': ('balance',)
        }),
        ('System Information', {
            'fields': ('created_date',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['transaction_id', 'account', 'transaction_type', 'amount', 'date_time']
    list_filter = ['transaction_type', 'date_time']
    search_fields = ['transaction_id', 'account__account_number', 'account__account_holder_name']
    ordering = ['-date_time']
    readonly_fields = ['transaction_id', 'date_time']
    list_per_page = 50

    fieldsets = (
        ('Transaction Information', {
            'fields': ('transaction_id', 'account', 'transaction_type', 'amount')
        }),
        ('System Information', {
            'fields': ('date_time',),
            'classes': ('collapse',)
        }),
    )
