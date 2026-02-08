from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Product
# Create your views here.

def index(request):
    return render(request, 'home.html')
def product(request):
    products = Product.objects.all()

    context = {
        'product_list': products,
    }

    return render(request, 'product.html', context)

def detail(request, ):
    product = get_object_or_404(Product, pk=id) # pk - primary key
    context = {
        'product': product
    }

    return render(request, 'detail.html', context)