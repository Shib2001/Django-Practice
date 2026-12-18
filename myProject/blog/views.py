from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("Welcome to the Blog Home Page!")

def about(request):
    return HttpResponse("This is the About Page of the Blog.")

def year_archive(request, year):
    return HttpResponse(f"This is the archive for {year}.")

def post_detail(request, post_id):
    return HttpResponse(f"This is the detail view for post with ID: {post_id}")

def user_profile(request, username):
    return HttpResponse(f"This is the profile page for user: {username}")




