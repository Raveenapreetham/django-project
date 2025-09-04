from django.urls import path
from . import views

urlpatterns = [
    path('',views.Home_page,name='Home_page'),
    path('home/',views.Home_page,name='Home_page'),
    path('register/',views.Register_page,name='Register_page'),
    path('login/',views.Login_page,name='Login_page'),
    path('dashboard/',views.dashboard,name='dashboard'),

    path('mobile/',views.Mobile,name='Mobile'),
    path('saree/',views.Saree,name='Saree'),
    path('kurtis/',views.Kurtis,name='Kurtis'),
    path('shirts/',views.Shirts,name='Shirts'),
    path('bags/',views.Bags,name='Bags'),
    path('logout/',views.Logout_page,name='Logout_page'),

    path('nuts/',views.Nuts,name='Nuts'),
    path('skincare/',views.Skincare,name='Skincare'),
    path('toys/',views.Toys,name='Toys'),
    path('watch/',views.Watch,name='Watch'),
    path('fruits/',views.Fruits,name='Fruits'),

    


    path('cart/',views.Cart_page,name='Cart_page'),
    path('addcart/',views.Addcart,name='Addcart'),
    path('cart/update_quantity/<int:item_id>/', views.update_cart_quantity, name='update_cart_quantity'),
    path('cart/removecart/<int:id>/',views.Remove_cart,name='Remove_cart'),

    
    path('account/',views.account_page,name='account_page'),
    path('about/',views.About,name='About'),
    path('contact/',views.Contact,name='Contact'),
    path('feedback/',views.Feedback_page,name='feedback'),

    path("buynow/", views.Buy_now, name="buy_now"),
    path("placeorder/", views.Place_order, name="place_order"),
]
