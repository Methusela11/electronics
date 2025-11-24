from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'index.html')

def shop(request):
    return render(request, 'shop.html')

def contact(request):
    return render(request, 'contact.html')

def checkout(request):
    return render(request, 'cheackout.html')

def cart(request):
    return render(request, 'cart.html')

def single(request):
    return render(request, 'single.html')

def bestseller(request):
    return render(request, 'bestseller.html')

