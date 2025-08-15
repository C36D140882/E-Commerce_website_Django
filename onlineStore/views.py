from django.shortcuts import render,redirect
from django.contrib import messages
from .models import Registerpage,Product
from datetime import datetime
from .decorators import login_Required

@login_Required
def Home_page(request):
    return render(request,'home.html')

#---- Cart ----
@login_Required
def Cart_page(request):
    cart_items=Product.objects.all()
    return render(request,'cart.html',{'cart_items':cart_items})

#---product Add Cart ----
@login_Required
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
    all_category=['mobile','laptop','headset','powerbank','shoes']
    if category not in all_category:
        category='mobile'
    return render(request,f'{category}.html')

#---product Remove Cart ----
def Remove_cart(request,id:int):
    if request.method == 'POST':
        item=Product.objects.get(id=id)
        item.delete()
        messages.success(request, "Item removed for cart")
    return redirect('/cart/')

#---- Dashboard ----
@login_Required
def dashboard(request):
    return render(request,'dashboard.html')

#---- Register ----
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
        RegData={'username': username, 'email': email, 'password': password, 'phone_num':phone_num}
        Registerpage.objects.create(**RegData)
        messages.success(request,"Registration successful")
        return redirect('/login/')
    return render(request,'register.html')

#---- Login ----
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
            messages.error(request,'Invaild username or password')
    return render(request,'login.html')

#---- Logout ----
def Logout_page(request):
    request.session.flush()
    return redirect('/login/')

#---- Account ----
@login_Required
def account_page(request):
    user = Registerpage.objects.get(username=request.session['username'])
    if request.method == 'POST':
        new_phone_no = request.POST.get('mobile')
        user.phone_num = new_phone_no
        user.save()
    context = {
        'user': user
    }
    return render(request,'account.html',context)
   
#--- All Category ----  
# @login_Required
# def All_Category(request, page_name: str):
#     template_name=f'{page_name.lower()}.html'
#     return render(request,template_name)

@login_Required
def Mobile(request):
    return render(request,'mobile.html')

@login_Required
def Laptop(request):
    return render(request,'laptop.html')

@login_Required
def Headset(request):
    return render(request,'headset.html')

@login_Required
def Powerbank(request):
    return render(request,'powerbank.html')

@login_Required
def Shoes(request):
    return render(request,'shoes.html')
