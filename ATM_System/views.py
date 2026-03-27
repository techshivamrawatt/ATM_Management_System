from django.shortcuts import render,redirect
from app_feature.models import customerDetails,accountOpening
import random
from decimal import Decimal

def register(request):
    message = ''
    try:
        if request.method=='POST':
            name = request.POST.get('name')
            email = request.POST.get('email')
            phone = request.POST.get('phone')
            address = request.POST.get('address')
            account = str(random.randint(10**9, 10**12-1))

            data = accountOpening(
                name=name,
                email=email,
                phone=phone,
                address=address,
                account_Number=account
            )
            data.save()
            return render(request, 'account.html', {'name':name, 'account':account})
    except Exception as e:
        message = f'error {e}' 
    return render(request, 'register.html', {'message':message})           

def login(request):
    message = ''
    if request.method == 'POST':
        try:
            accountNo = str(request.POST.get('accountNo'))
            pin = str(request.POST.get('pin'))
            user = accountOpening.objects.get(account_Number=accountNo, pin=pin)
            return render(request, 'dashboard.html', {'accountNo':accountNo})
        except Exception as e:
            message = f"error {e}"
        except accountOpening.DoesNotExist:
            message = 'user not exists'    

    return render(request, 'login.html', {'message': message})

def createpin(request):
    message = ''
    try:
        if request.method=='POST':
            accountNo = request.POST.get('accountNo')
            pin = request.POST.get('pin')
            account = accountOpening.objects.get(account_Number=accountNo)
            account.pin = pin
            account.save()
            return redirect('login')
    except Exception as e:
        message = 'account does not exists'    
    return render(request, 'createpin.html', {'message':message})


def withdrawal(request,accountNo):
    message = ''
    if request.method=='POST':
        amount = Decimal(request.POST.get('amount'))
        data = accountOpening.objects.get(account_Number=accountNo)
        if amount <= data.balance and amount > 0:
            data.balance -= amount
            data.save()
            message = data.balance
        else:
            message = 'Insufficient balance'      
    return render(request, 'withdrawal.html', {'message':message, 'accountNo':accountNo})

def deposite(request, accountNo):
    message = ''
    if request.method=='POST':
        amount = Decimal(request.POST.get('amount'))
        data = accountOpening.objects.get(account_Number=accountNo)
        if amount <= 0:
            message = 'Please enter correct value'
        else:
            data.balance += amount
            data.save()
            message = data.balance
    return render(request, 'deposite.html', {'message':message, 'accountNo':accountNo})

def checkbalance(request, accountNo):
    data = accountOpening.objects.get(account_Number=accountNo)
    message = data.balance
    return render(request, 'balance.html', {'message':message, 'accountNo':accountNo}) 

def dashboard(request,accountNo):
    data = accountOpening.objects.get(account_Number=accountNo)
    return render(request, 'dashboard.html', {'accountNo':accountNo})           
