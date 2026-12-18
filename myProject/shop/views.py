from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("Welcome to the Shop Home Page!")

def products(request):
    return HttpResponse("This is the Products Page of the Shop.")

def product_detail(request, product_id):
    return HttpResponse(f"This is the detail page for product with ID: {product_id}.")

def product_detail_by_name(request, product_name):
    return HttpResponse(f"This is the detail page for product: {product_name}.")


# def product_category(request, category_name, category_id):
#     return HttpResponse(f"This is the category page for products in: {category_name} and its ID is: {category_id}.")

# But we will use kwargs here 


def product_category(request, **kwargs):
    category_name = kwargs.get('category_name')
    category_id = kwargs.get('category_id')
    return HttpResponse(f"This is the category page for products in: {category_name} and its ID is: {category_id}.")

