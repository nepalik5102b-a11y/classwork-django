from django.contrib import admin
from .models import Product
from .models import Form
# Register your models here.

# admin.py
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # If your model uses 'title' instead of 'name', change it here:
    list_display = ('title', 'price','describe')  # <-- Fix this line
  

@admin.register(Form)
class FormAdmin(admin.ModelAdmin):
    list_display=('name','age','email','message')
    