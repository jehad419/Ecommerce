from django.urls import path
from .import views

urlpatterns=[
    path('',views.product_list, name='product_list'),
    path('product_detail/<slug:slug>',views.product_detail, name="product_detail"),
    path('about/',views.about,name="about")
    
]