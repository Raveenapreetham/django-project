from django.shortcuts import render,redirect
from django.contrib import messages
from flask import json
from decimal import Decimal
from django.http import JsonResponse
from .models import Registerpage,Product,Feedback, Orderpage
from datetime import datetime
from .decorators import login
from django.shortcuts import get_object_or_404



def Home_page(request):
    return render(request,'home.html')

def Register_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        phone_num=request.POST.get('phone_num')
        if Registerpage.objects.filter(username=username).exists():
            messages.error(request,"Username already exists")
            return redirect('/register/')
        if Registerpage.objects.filter(email=email).exists():
            messages.error(request,"Email already exists")
            return redirect('/register/')
        if password != confirm_password:
            messages.error(request,"Passwords do not match")
            return redirect('/register/')
            email = request.POST.get("email", "").strip().lower()

        
        RegData={'username': username, 'email': email, 'password': password, 'phone_num':phone_num}
        Registerpage.objects.create(**RegData)
        messages.success(request,"Registration successful")
        return redirect('/login/')
    return render(request,'register.html')

def Login_page(request):
    if request.method =='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=Registerpage.objects.filter(username=username,password=password).first()
        if user:
            request.session['username']=username
            request.session['Login_at']=datetime.now().strftime("%y-%m-%d %H:%M:%S")
            return redirect('/dashboard/')
        else:
            messages.error(request,'Invalid username or password')
    return render(request,'login.html')


def dashboard(request):
    return render(request,'dashboard.html')

def Mobile(request):
    return render(request,'mobile.html')

def Saree(request):
    return render(request,'saree.html')

def Kurtis(request):
    return render(request,'kurtis.html')

def Bags(request):
    return render(request,'bags.html')

def Shirts(request):
    return render(request,'shirts.html')

def Skincare(request):
    return render(request,'skincare.html')

def Toys(request):
    return render(request,'Toys.html')

def Watch(request):
    return render(request,'watch.html')

def Fruits(request):
    return render(request,'fruits.html')

def Nuts(request):
    return render(request,'nuts.html')


def Cart_page(request):
    cart_items=Product.objects.all()
    return render(request,'cart.html',{'cart_items':cart_items})

def Addcart(request):
    if request.method == 'POST':
        product_category = request.POST.get('category')
        product_name = request.POST.get('name')
        product_image = request.POST.get('image')
        product_price = request.POST.get('price')
        

        product={'product_category':product_category,'product_name':product_name,'product_image':product_image,'product_price':product_price}  
        if product:
            Product.objects.create(**product)
            return redirect('/cart/')
    category=request.POST.get('category','mobile')
    all_category=['mobile','kurtis','saree','bags',
                  'shirts','fruits','watch','nuts','skincare','toys'
    ]
    if category not in all_category:
        category='mobile'
    return render(request,f'{category}.html')

def update_cart_quantity(request, item_id):
    if request.method == "POST":
        data = json.loads(request.body)
        quantity = int(data.get("quantity", 1))
        cart_item = Product.objects.get(id=item_id, user=request.user)
        cart_item.quantity = quantity
        cart_item.save()
        return JsonResponse({"success": True, "quantity": quantity})
    return JsonResponse({"success": False})

def Remove_cart(request,id:int):
    if request.method == 'POST':
        item=Product.objects.get(id=id)
        item.delete()
        messages.success(request, "Item removed for cart")
    return redirect('/cart/')

def Logout_page(request):
    request.session.flush()
    return redirect('/login/')

def account_page(request):
    # If no username in session, redirect to login
    if 'username' not in request.session:
        return redirect('/login/')
    
    # Safe to fetch user now
    try:
        user = Registerpage.objects.get(username=request.session['username'])
    except Registerpage.DoesNotExist:
        return redirect('login')  # if user not found in DB

    if request.method == 'POST':
        new_phone_no = request.POST.get('mobile')
        if new_phone_no:  # update only if mobile given
            user.phone_num = new_phone_no
            user.save()

    context = {'user': user}
    return render(request, 'account.html', context)


def About(request):
    return render(request,'about.html')

def Feedback_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        rate= request.POST.get('rating')
        message = request.POST.get('message')
        user={'name':name,'email':email,'rate':rate,'message':message}
        Feedback.objects.create(**user)
        messages.success(request, "Thank you for your feedback!")
        return redirect('/feedback/')
    return render(request,'feedback.html')
      


def Place_order(request):
    if request.method == "POST":
       
        name = request.POST.get("name")
        price = Decimal(request.POST.get("price"))
        image = request.POST.get("image")
        category = request.POST.get("category")
        quantity = int(request.POST.get("quantity"))
        customer_name = request.POST.get("customer_name")
        
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        customer_name = request.POST.get("customer_name")
        
        email = request.POST.get("email")
        if not email or not email.endswith("@gmail.com"):
            messages.error(request, "Only @gmail.com emails are allowed.")
            return redirect("/placeorder/")

        subtotal = price * quantity
        gst = subtotal * Decimal("0.2")       
        discount = subtotal * Decimal("0.25") 
        total_amount = subtotal + gst - discount

        order = Orderpage.objects.create(
            name=name,
            category=category,
            price=price,
            image=image,
            quantity=quantity,
            customer_name=customer_name,
            email=email,
            phone=phone,
            address=address,
            gst=gst,
            discount=discount,
            total_amount=total_amount
        )
        return render( request, "success.html", {"order": order, "total_price": total_amount, "customer_name": customer_name,
            "email": email
        })

       
    return redirect("/home/")

def Buy_now(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get("price")
        image = request.POST.get("image")
        category = request.POST.get("category")
        quantity = request.POST.get("quantity") 
        price = Decimal(price)
        quantity = int(quantity)
        subtotal = price * quantity
        gst = subtotal * Decimal("0.2")       
        discount = subtotal * Decimal("0.25") 
        total = subtotal + gst - discount

        order = {
            "name": name,
            "price": price,
            "image": image,
            "category": category,
            "quantity": quantity,
            "subtotal": subtotal,
            "gst": gst,
            "discount": discount,
            "total": total
        }

        return render(request, "placeorder.html", {"order": order, 'price':order['price'] * order['quantity']})

    return redirect("/home/")  

def Contact(request):
    return render(request,'contact.html')

