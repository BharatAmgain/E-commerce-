from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def shop_page(request):
    return render(request, 'shop.html')

def collections_page(request):
    return render(request, 'collections.html')

def about_page(request):
    return render(request, 'about.html')

def contact_page(request):
    return render(request, 'contact.html')