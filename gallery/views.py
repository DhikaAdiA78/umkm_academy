from django.shortcuts import render, get_object_or_404
from .models import Product

def gallery_list(request):
    category = request.GET.get('category', '')
    products = Product.objects.all()

    if category:
        products = products.filter(category=category)

    return render(request, 'gallery/gallery_list.html', {
        'products': products,
        'selected_category': category,
    })

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'gallery/product_detail.html', {
        'product': product
    })