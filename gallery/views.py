from django.shortcuts import render, get_object_or_404
from .models import Product

def gallery_list(request):
    products = Product.objects.all().order_by('-created_at')
    selected_category = request.GET.get('category') or request.GET.get('kategori')

    if selected_category and selected_category != 'all':
        if hasattr(Product, 'category'):
            products = products.filter(category__iexact=selected_category)
        elif hasattr(Product, 'kategori'):
            products = products.filter(kategori__iexact=selected_category)

    return render(request, 'gallery/gallery_list.html', {
        'products': products,
        'selected_category': selected_category,
    })

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'gallery/product_detail.html', {'product': product})