from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),            # Main page (index)
    path('about/', views.about, name='about'),     # About page
    path('contact/', views.contact, name='contact'), # Contact page
]
