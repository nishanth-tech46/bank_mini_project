from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum, Q
from django.utils import timezone
from datetime import datetime, timedelta
import uuid
from .models import Account, Transaction
from .forms import AccountForm, DepositForm, WithdrawForm, SearchForm


def home(request):
    return render(request, 'home.html')


def dashboard(request):
    total_accounts = Account.objects.count()
    total_deposits = Transaction.objects.filter(transaction_type='deposit').aggregate(Sum('amount'))['amount__sum'] or 0
    total_withdrawals = Transaction.objects.filter(transaction_type='withdrawal').aggregate(Sum('amount'))['amount__sum'] or 0
    total_balance = Account.objects.aggregate(Sum('balance'))['balance__sum'] or 0
    recent_transactions = Transaction.objects.all()[:10]

    context = {
        'total_accounts': total_accounts,
        'total_deposits': total_deposits,
        'total_withdrawals': total_withdrawals,
        'total_balance': total_balance,
        'recent_transactions': recent_transactions,
    }
    return render(request, 'dashboard.html', context)


def create_account(request):
    if request.method == 'POST':
        form = AccountForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully!')
            return redirect('accounts_list')
    else:
        form = AccountForm()
    return render(request, 'create_account.html', {'form': form})


def accounts_list(request):
    accounts = Account.objects.all()
    search_query = request.GET.get('query', '')
    
    if search_query:
        accounts = accounts.filter(
            Q(account_number__icontains=search_query) |
            Q(account_holder_name__icontains=search_query)
        )
    
    context = {
        'accounts': accounts,
        'search_query': search_query,
    }
    return render(request, 'accounts_list.html', context)


def view_account(request, account_id):
    account = get_object_or_404(Account, id=account_id)
    return render(request, 'view_account.html', {'account': account})


def edit_account(request, account_id):
    account = get_object_or_404(Account, id=account_id)
    if request.method == 'POST':
        form = AccountForm(request.POST, instance=account)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account updated successfully!')
            return redirect('view_account', account_id=account.id)
    else:
        form = AccountForm(instance=account)
    return render(request, 'edit_account.html', {'form': form, 'account': account})


def delete_account(request, account_id):
    account = get_object_or_404(Account, id=account_id)
    if request.method == 'POST':
        account.delete()
        messages.success(request, 'Account deleted successfully!')
        return redirect('accounts_list')
    return render(request, 'delete_account.html', {'account': account})


def deposit(request):
    if request.method == 'POST':
        form = DepositForm(request.POST)
        if form.is_valid():
            account_number = form.cleaned_data['account_number']
            amount = form.cleaned_data['amount']
            
            try:
                account = Account.objects.get(account_number=account_number)
                account.balance += amount
                account.save()
                
                transaction_id = f"TXN{uuid.uuid4().hex[:12].upper()}"
                Transaction.objects.create(
                    transaction_id=transaction_id,
                    account=account,
                    transaction_type='deposit',
                    amount=amount
                )
                
                messages.success(request, f'Deposit of {amount} successful!')
                return redirect('accounts_list')
            except Account.DoesNotExist:
                messages.error(request, 'Account not found!')
    else:
        form = DepositForm()
    return render(request, 'deposit.html', {'form': form})


def withdraw(request):
    if request.method == 'POST':
        form = WithdrawForm(request.POST)
        if form.is_valid():
            account_number = form.cleaned_data['account_number']
            amount = form.cleaned_data['amount']
            
            try:
                account = Account.objects.get(account_number=account_number)
                if account.balance < amount:
                    messages.error(request, 'Insufficient balance!')
                else:
                    account.balance -= amount
                    account.save()
                    
                    transaction_id = f"TXN{uuid.uuid4().hex[:12].upper()}"
                    Transaction.objects.create(
                        transaction_id=transaction_id,
                        account=account,
                        transaction_type='withdrawal',
                        amount=amount
                    )
                    
                    messages.success(request, f'Withdrawal of {amount} successful!')
                    return redirect('accounts_list')
            except Account.DoesNotExist:
                messages.error(request, 'Account not found!')
    else:
        form = WithdrawForm()
    return render(request, 'withdraw.html', {'form': form})


def balance(request, account_id):
    account = get_object_or_404(Account, id=account_id)
    last_deposit = Transaction.objects.filter(account=account, transaction_type='deposit').first()
    last_withdrawal = Transaction.objects.filter(account=account, transaction_type='withdrawal').first()
    transaction_history = Transaction.objects.filter(account=account)[:20]
    
    context = {
        'account': account,
        'last_deposit': last_deposit,
        'last_withdrawal': last_withdrawal,
        'transaction_history': transaction_history,
    }
    return render(request, 'balance.html', context)


def transaction_history(request):
    transactions = Transaction.objects.all()
    filter_type = request.GET.get('filter', '')
    
    if filter_type == 'deposit':
        transactions = transactions.filter(transaction_type='deposit')
    elif filter_type == 'withdrawal':
        transactions = transactions.filter(transaction_type='withdrawal')
    elif filter_type == 'today':
        today = timezone.now().date()
        transactions = transactions.filter(date_time__date=today)
    elif filter_type == 'month':
        month_start = timezone.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        transactions = transactions.filter(date_time__gte=month_start)
    
    context = {
        'transactions': transactions,
        'filter_type': filter_type,
    }
    return render(request, 'transaction_history.html', context)


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')
