from django.contrib import admin
from .models import  Registerpage, Product, Feedback, Orderpage

# Register your models here.
admin.site.register(Registerpage)
admin.site.register(Product)
admin.site.register(Feedback)
admin.site.register(Orderpage)
