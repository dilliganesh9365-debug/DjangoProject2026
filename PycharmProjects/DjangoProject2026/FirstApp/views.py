from django.shortcuts import render
def home(request):
    return render(request,'FirstApp/home.html')

def about(request):
    return render(request,'FirstApp/about.html')

def contact(request):
    return render(request,'FirstApp/contact.html')

def product(request):
    return render(request,'FirstApp/product.html')
