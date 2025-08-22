from django.urls import path
from . import views

urlpatterns = [
    path('',views.Home_page,name='Home_page'),
    path('home/',views.Home_page,name='Home_page'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('about/',views.About,name='About'),
    path('contact/',views.Contact,name='Contact'),
    path('feedback/',views.Feedback_page,name='feedback'),
    
    path('cart/',views.Cart_page,name='Cart_page'),
    path('addcart/',views.Addcart,name='Addcart'),
    path('cart/update_quantity/<int:item_id>/', views.update_cart_quantity, name='update_cart_quantity'),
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
    path('watch/',views.Watch,name='watch'),
    path('camera/',views.Camera,name='camera'),
    path('charger/',views.Charger,name='charger'),
    path('tab/',views.Tab,name='tab'),
    path('speaker/',views.Speaker,name='speaker'),

    path("buynow/", views.Buy_now, name="buy_now"),
    path("placeorder/", views.Place_order, name="place_order"),
]
