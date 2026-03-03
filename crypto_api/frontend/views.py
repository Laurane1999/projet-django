from django.shortcuts import render

def login_page(request): return render(request,"login.html")
def register_page(request): return render(request,"register.html")
def wallet_page(request): return render(request,"wallet.html")
def transactions_page(request): return render(request,"transactions.html")
def history_page(request): return render(request,"history.html")