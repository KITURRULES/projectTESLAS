from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'index.html')

def cart(request):
    return render(request,'cart.html')

def pdetail(request):
    return render(request,'product-detail.html')

def checkout(request):
    return render(request,'checkout.html')


def plist(request):
    return render(request,'product-list.html')

def wlist(request):
    return render(request,'wishlist.html')

def spage(request):
    return render(request,'starter-page.html')