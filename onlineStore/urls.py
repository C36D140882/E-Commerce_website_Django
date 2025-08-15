from django.urls import path
from . import views

urlpatterns = [
    path('',views.Home_page,name='Home_page'),
    path('home/',views.Home_page,name='Home_page'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('cart/',views.Cart_page,name='Cart_page'),
    path('addcart/',views.Addcart,name='Addcart'),
    path('cart/removecart/<int:id>/',views.Remove_cart,name='Remove_cart'),
    
    path('register/',views.Register_page,name='Register_page'),
    path('login/',views.Login_page,name='Login_page'),
    path('logout/',views.Logout_page,name='Logout_page'),
    path('account/',views.account_page,name='account_page'),
    
    path('mobile/',views.Mobile,name='mobile'),
    path('laptop/',views.Laptop,name='laptop'),
    path('headset/',views.Headset,name='headset'),
    path('powerbank/',views.Powerbank,name='powerbank'),
    path('shoes/',views.Shoes,name='shoes'),

]
