from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .forms import * 
from .utils import *
from .decorators import *
# Create your views here.

def landingpage(request):
    return render(request,'landing.html')
@user_required("farmer") 
def farmerpage(request):
    return render(request,'farmer.html')
@user_required("public")
def publicpage(request):
    return render(request,'public.html')
@user_required("government")
def governmentpage(request):
    return render(request,'government.html')
@user_required("admin")
def adminpage(request):
    return render(request,'admin.html')
def userheader(request):
    return render(request,'userheader.html') 
def farmerheader(request):
    return render(request,'farmerheader.html') 
def governmentheader(request):
    return render(request,'governmentheader.html') 

def publicheader(request):
    return render(request,'publicheader.html') 
def adminheader(request):
    return render(request,'adminheader.html') 
def hello(request):
    return render(request,'hello.html') 

def  farmerreg(request):
    if request.method == 'POST':
        form = FarmerForm(request.POST)
        form2 = Loginform(request.POST)
        if form.is_valid() and form2.is_valid() :
            a=form2.save(commit=False)
            a.usertype='farmer'
            a.save()
            b=form.save(commit=False)
            b.login_id=a
            b.save()
            messages.success(request,'User data saved successfully')
            return redirect('login')
    else:        
        form =  FarmerForm()
        form2 = Loginform()
    return render(request,'farmerreg.html',{'form':form,'form2':form2}) 

def login(request):
    if request.method=='POST':
        form=Customloginform(request.POST)
        if form.is_valid():
            email=form.cleaned_data['email']
            password=form.cleaned_data['password']

            try:
                user=Logintable.objects.get(email=email)
                if user.password==password:
                    if user.usertype=='farmer':
                        request.session['farmer_id']=user.id
                        request.session['user_type']= "farmer"

                        return redirect('farmerpage')
                    elif user.usertype=='public':
                        request.session['public_id']=user.id
                        request.session['user_type']= "public"
                        return redirect('publicpage')
                    elif user.usertype=='admin':
                        request.session['admin_id']=user.id
                        request.session['user_type']= "admin"
                        return redirect('adminpage')
                    elif user.usertype=='government':
                        request.session['government_id']=user.id
                        request.session['user_type']= "government"
                        return redirect('governmentpage')
                else:
                    messages.error(request,'Invalid password')
            except Logintable.DoesNotExist:
                messages.error(request,'User Does Not Exist')
    else:
        form=Customloginform()
    return render(request,'login.html',{'form':form})
    
def logout(request):
    request.session.flush()
    return redirect('landingpage')

@user_required("farmer")
def farmerprofile(request):
    farmer_id=request.session.get('farmer_id')
    if farmer_id:
        farmer =get_object_or_404(Farmer,login_id=farmer_id)
    else:
        farmer = request.user.farmer
    return render(request,'farmerprofile.html',{'farmer':farmer}) 

@user_required("farmer")
def farmerproedit(request):
    id=request.session.get('farmer_id')
    print(id)
    user=get_object_or_404(Farmer,login_id=id)
    mail=get_object_or_404(Logintable,id=id)
    if request.method=='POST':
        form=FarmerForm(request.POST,instance=user)
        form2=farmerprofileeditform(request.POST,instance=mail)  
        if form.is_valid() and form2.is_valid():
            form2.save()
            form.save()
            return redirect('farmerpage')
    else:
        form=FarmerForm(instance=user)
        form2=farmerprofileeditform(instance=mail)
        return render(request,'farmerproedit.html',{'form':form,'form2':form2}) 

def  publicreg(request):
    if request.method == 'POST':
        form = PublicForm(request.POST)
        form2 = Loginform(request.POST)
        if form.is_valid() and form2.is_valid() :
            a=form2.save(commit=False)
            a.usertype='public'
            a.save()
            b=form.save(commit=False)
            b.login_id=a
            b.save()
            messages.success(request,'User data saved successfully')
            return redirect('login')
    else:        
        form =  PublicForm()
        form2 = Loginform()
    return render(request,'publicreg.html',{'form':form,'form2':form2})

@user_required("public")
def publicprofile(request):
    public_id=request.session.get('public_id')
    if public_id:
        public =get_object_or_404(Public,login_id=public_id)
    else:
        public = request.user.public
    return render(request,'publicprofile.html',{'public':public})  
     
@user_required("public") 
def publicproedit(request):
    id=request.session.get('public_id')
    print(id)
    user=get_object_or_404(Public,login_id=id)
    mail=get_object_or_404(Logintable,id=id)
    if request.method=='POST':
        form=PublicForm(request.POST,instance=user)
        form2=publicprofileeditform(request.POST,instance=mail)  
        if form.is_valid() and form2.is_valid():
            form2.save()
            form.save()
        return redirect('publicpage')
    else:
        form=PublicForm(instance=user)
        form2=publicprofileeditform(instance=mail)
    return render(request,'publicproedit.html',{'form':form,'form2':form2}) 

@user_required("farmer") 
def productregister(request): 
    id=request.session.get('farmer_id')
    if not id:
        return redirect('login')
    farmerid=get_object_or_404(Logintable,id=id)
    if request.method == 'POST':
        form = ProductForm(request.POST,request.FILES)
        if form.is_valid():
            a=form.save(commit=False)
            a.login_id=farmerid
            a.save()
            messages.success(request,"Product added successfully!!")
            return redirect('productregister')
    else:         
        form = ProductForm()
    return render(request,'productregister.html',{'form': form}) 

@user_required("farmer") 
def productedit(request):
    
    id=request.session.get('farmer_id')
    user=Logintable.objects.get(id=id)
    data=product.objects.filter(login_id=user)
    return render(request, 'productedit.html', {'data': data}) 
         
@user_required("farmer") 
def productdelete(request, id):
    data = get_object_or_404(product, id=id)
    data.delete()
    return redirect('productedit') 
@user_required("farmer") 
def productupdate(request,id):
    
    user =get_object_or_404(product,id=id)
    if request.method == 'POST':
        form = ProductForm(request.POST,instance=user)
        if form.is_valid():
            form.save()
            return redirect('productedit')
    else:         
        form =ProductForm(instance=user)
    return render(request,'productupdate.html',{'form': form}) 

def farmerlist(request):
    data=Farmer.objects.all()
    return render(request,'farmerlist.html',{'data':data}) 
@user_required("public")
def productdisplay(request):
    
    data = product.objects.all()
    return render(request, 'productdisplay.html', {'data':data}) 
@user_required("admin")
def publiclist(request):
    data=Public.objects.all()
    return render(request,'publiclist.html',{'data':data})    

# direct('farmerlist')  def farmertdelete(request, id):
#     data = get_object_or_404(Logintable, id=id)
#     data.delete()
#     return re
@user_required("public")
def addtocart(request,id):
    productdata=get_object_or_404(product,id=id)
    id1=request.session.get('public_id')
    user=Logintable.objects.get(id=id1)
    data=cart.objects.create(product_id=productdata,public_login_id= user,total_amount=productdata.price)
    messages.success(request," successfully added to cart !!")

    return redirect('productdisplay')
@user_required("public")
def cartdisplay(request):
    id=request.session.get('public_id')
    user=Logintable.objects.get(id=id)
    p=product.objects.filter(quantity__gt=0)
    print("hii",p)
    cartdata=[]
    for i in p:
        data = cart.objects.filter(public_login_id=user, status=0, product_id=i)

        if data:  
            cartdata.extend(data) 

    print(cartdata)
    totalprice = sum(float(d.total_amount) for d in cartdata )
    return render(request, 'cart.html', {'cartdata':cartdata,'totalprice':totalprice}) 
@user_required("public")
def cartdelete(request, id):
    data = get_object_or_404(cart, id=id)
    data.delete()
    return redirect('cartdisplay')        
@user_required("public")
def payments(request,price):
    id=request.session.get('public_id')
    print(id)
    user=Logintable.objects.get(id=id)
    data = cart.objects.filter(public_login_id=user,status=0 )

    user=Logintable.objects.get(id=id)
    totalprice=float(price)

    
    if request.method == 'POST':
       
        form = paymentForm(request.POST)
        if form.is_valid():
           
            a=form.save(commit=False)
            for d in data:
                d.status=1
                d.save()
            a.user_id=user
            a.amount=totalprice
            a.save()    
            
            messages.success(request,'payment successfully occured')
            return redirect('cartdisplay')
    else:        
        form =  paymentForm()
    return render(request,'payment.html',{'form':form})
@user_required("public")
def buyedproduct(request):
    id=request.session.get('public_id')
    if not id:
        return redirect('login')
    user=Logintable.objects.get(id=id)
    data = cart.objects.filter(public_login_id=user,status=1)
    return render(request, 'buyedproduct.html', {'data':data})
@user_required("public")
def productcancel(request,id):
    data=cart.objects.get(id=id)
    data.status=2
    data.save()
    messages.success(request," deleted !!")
    return redirect('buyedproduct')
@user_required("admin")
def alerts(request):
    if request.method == 'POST':
        form = alertForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"data entered successfully!!")
            return redirect('alerts')
    else:         
        form = alertForm()
    return render(request,'alert.html',{'form': form}) 
@user_required("admin")
def alertedit(request):
    
    data = alert.objects.all()
    return render(request, 'alertedit.html', {'data':data}) 
@user_required("admin")
def alertdelete(request, id):
    data = get_object_or_404(alert, id=id)
    data.delete()
    return redirect('alertedit')     
@user_required("farmer")
def alertdisplay(request):
    
    data = alert.objects.all().order_by('-current_date')
    return render(request, 'alertdisplay.html', {'data':data})    
@user_required("farmer")   
def purchased(request):
     id=request.session.get('farmer_id')
     user=Logintable.objects.get(id=id)
     products=product.objects.filter(login_id=user)
     data = cart.objects.filter(product_id__in=products).exclude(status=0)
     purchasedata=[]
     for i in data:
         public_id=Public.objects.get(login_id=i.public_login_id)
         print(public_id)
         
         purchasedata.append({
             'public_id':public_id,
             'data':i
             })
         
     return render(request, 'purchased.html', {'purchasedata':purchasedata})
@user_required("admin")
def alertupdate(request,id):
    admin =get_object_or_404(alert,id=id)
    if request.method == 'POST':
        form = alertForm(request.POST,instance=admin)
        if form.is_valid():
            form.save()
            return redirect('alertedit')
    else:         
        form =alertForm(instance=admin)
    return render(request,'alertupdate.html',{'form': form}) 

def requestss(request):
     id=request.session.get('farmer_id')
     user=Logintable.objects.get(id=id)
     products=product.objects.filter(login_id=user)
     data = cart.objects.filter(product_id__in=products,status=0)
     requestdata=[]
     for i in data:
         public_id=Public.objects.get(login_id=i.public_login_id)
         print(public_id)
         
         requestdata.append({
             'public_id':public_id,
             'data':i
             })
         
     return render(request, 'request.html', {'requestdata':requestdata})
@user_required("public")
def addquantity(request,id):
    user =get_object_or_404(cart,id=id)
    amnt =user.product_id.price
    print("pro",amnt)
    
    if request.method == 'POST':
        form = quantityForm(request.POST,instance=user)
        if form.is_valid():
            qnt=form.cleaned_data['quantity']
            if user.product_id.quantity>=qnt:
                t_am = float(amnt)
                t_am *= qnt
                print("hii",t_am)

                a=form.save(commit=False)
                a.total_amount = t_am
            
                a.save()
            else:
                messages.error(request,"Try a small quantity")

            
            return redirect('cartdisplay')
    else:         
        form = quantityForm(instance=user)
    return render(request,'quantity.html',{'form': form}) 
@user_required("farmer")
def productdisplays(request):
    id=request.session.get('farmer_id')
    user=Logintable.objects.get(id=id)
    products=product.objects.filter(login_id=user)
    data = cart.objects.select_related('product_id').filter(product_id__login_id=user)
    for i in data:
        print(i.product_id.product_name)
    
         
    return render(request, 'productdisplays.html', {'data':data})

def productapprove(request,id):
    product=cart.objects.get(id=id)
    product.availability_status=1
    product.save()
    return redirect('productdisplays')


def productreject(request,id):
    c=cart.objects.get(id=id)
    c.availability_status=2
    c.save()
    return redirect('productdisplays')

@user_required("public")
def seperatepayment(request,cartid):
    id=request.session.get('public_id')
    print(id)
    user=Logintable.objects.get(id=id)
    data = cart.objects.get(id=cartid)
    prod=product.objects.get(id=data.product_id.id)
    
    if request.method == 'POST':
       
        form = paymentForm(request.POST)
        if form.is_valid():
           
            a=form.save(commit=False)
            data.status=1
            data.save()
            prod.quantity -= data.quantity
            prod.save()
            a.user_id=user
            a.amount=data.total_amount
            a.save()    
            
            messages.success(request,'payment successfully occured')
            return redirect('cartdisplay')
    else:        
        form =  paymentForm()
    return render(request,'payment.html',{'form':form})   
@user_required("public")
def complaint(request):
    id=request.session.get('public_id')
    user=Public.objects.get(login_id=id)
   
    if request.method == 'POST':
        form = complaintForm(request.POST)
        if form.is_valid():
            a= form.save(commit=False)
            a.user_id=user
            a.save()
            messages.success(request,"data entered successfully!!")
            return redirect('publicpage')
    else:         
        form = complaintForm()
    return render(request,'complaints.html',{'form': form}) 
@user_required("public")
def complaintsedit(request):
    
    data = complaints.objects.all()
    return render(request, 'complaintedit.html', {'data':data}) 
                       
@user_required("public")
def complaintsupdate(request,id):
    id=get_object_or_404(complaints,id=id)
    if request.method == 'POST':
        form = complaintForm(request.POST,instance=id)
        if form.is_valid():
            form.save()
            return redirect('complaintsedit')
    else:         
        form =complaintForm(instance=id)
    return render(request,'complaintsupdate.html',{'form': form})   
@user_required("admin")     
def complaintdisplay(request):
    
    data = complaints.objects.all()
    return render(request, 'complaintdisplay.html', {'data':data}) 
@user_required("admin")
def complaintreply(request,id):
    id=get_object_or_404(complaints,id=id)
    if request.method == 'POST':
        form = replyForm(request.POST,instance=id)
        if form.is_valid():
            form.save()
            return redirect('complaintdisplay')
    else:         
        form =replyForm(instance=id)
    return render(request,'complaintreply.html',{'form': form}) 
@user_required("public")
def complaintdelete(request, id):
    data = get_object_or_404(complaints, id=id)
    data.delete()
    return redirect('complaintsedit') 
@user_required("government")
def addsubsidyproduct(request):
    if request.method == 'POST':
        form = subsidyproductForm(request.POST,request.FILES)
        if form.is_valid():
            print("hii4")
            form.save()

            messages.success(request,"data entered successfully!!")
            return redirect('governmentpage')
    else:         
        form = subsidyproductForm()
    return render(request,'subsidyproduct.html',{'form': form})
@user_required("government")
def subsidyproductedit(request):
    
    data=subsidyproduct.objects.all()
    return render(request, 'subsidyproductedit.html', {'data':data})
@user_required("government")
def subsidyproductdelete(request, id):
    data = get_object_or_404(subsidyproduct, id=id)
    data.delete()
    return redirect('subsidyproductedit')  
@user_required("government")
def subsidyproductupdate(request,id):
    data =get_object_or_404(subsidyproduct,id=id)
    if request.method == 'POST':
        form = subsidyproductForm(request.POST,request.FILES,instance=data)
        if form.is_valid():
            form.save()
            return redirect('subsidyproductedit')
    else:         
        form =subsidyproductForm(instance=data)
    return render(request,'subsidyproductupdate.html',{'form': form})     
@user_required("farmer")
def subsidyproductdisplay(request):
    
    data = subsidyproduct.objects.all()
    return render(request, 'subsidyproductdisplay.html', {'data':data}) 

@user_required("farmer")
def subsidyaddtocart(request,id):
    productdata=get_object_or_404(subsidyproduct,id=id)
    logid=request.session.get('farmer_id')
    farmerdata=Farmer.objects.get(login_id=logid)
    subsidycart.objects.create(product_id=productdata,farmer_id= farmerdata,total_amount=productdata.price)
    messages.success(request," successfully added to cart !!")

    return redirect('subsidyproductdisplay')
@user_required("farmer")
def subsidycartdisplay(request):
    id=request.session.get('farmer_id')
    farmerdata=Farmer.objects.get(login_id=id)
    data = subsidycart.objects.filter(farmer_id=farmerdata,status=0)
    print(data)
    totalprice = sum(float(d.total_amount) for d in data )
    return render(request, 'subsidycart.html', {'data':data,'totalprice':totalprice})
@user_required("farmer")
def subsidyquantity(request,id):
    user =get_object_or_404(subsidycart,id=id)
    amnt =user.product_id.price
    print("pro",amnt)
    
    if request.method == 'POST':
        form = subsidyquantityForm(request.POST,instance=user)
        if form.is_valid():
            qnt=form.cleaned_data['quantity']
            t_am = float(amnt)
            t_am *= qnt
            print("hii",t_am)

            a=form.save(commit=False)
            a.total_amount = t_am
           
            a.save()

            
            return redirect('subsidycartdisplay')
    else:         
        form = subsidyquantityForm(instance=user)
    return render(request,'subsidyquantity.html',{'form': form}) 
@user_required("farmer")
def subsidycartdelete(request, id):
    data = get_object_or_404(subsidycart, id=id)
    data.delete()
    return redirect('subsidycartdisplay')  
@user_required("farmer")
def subsisdyseperatepayment(request,cartid):
    id=request.session.get('farmer_id')
    print(id)
    user=Logintable.objects.get(id=id)
    data = subsidycart.objects.get(id=cartid)
    prod=subsidyproduct.objects.get(id=data.product_id.id)
    
    if request.method == 'POST':
       
        form = paymentForm(request.POST)
        if form.is_valid():
           
            a=form.save(commit=False)
            data.status=1
            
            data.quantity -= data.quantity
            data.save()
            a.user_id=user
            a.amount=data.total_amount
            a.save()    
            
            messages.success(request,'payment successfully occured')
            return redirect('subsidycartdisplay')
    else:        
        form =  paymentForm()
    return render(request,'payment.html',{'form':form})   
@user_required("farmer")
def subsisdypayments(request,price):
    id=request.session.get('farmer_id')
    print(id)
    user=Farmer.objects.get(id=id)
    data = subsidycart.objects.filter(farmer_id=user,status=0 )

    user=Logintable.objects.get(id=id)
    totalprice=float(price)

    
    if request.method == 'POST':
       
        form = paymentForm(request.POST)
        if form.is_valid():
           
            a=form.save(commit=False)
            for d in data:
                d.status=1
                d.save()
            a.user_id=user
            a.amount=totalprice
            a.save()    
            
            messages.success(request,'payment successfully occured')
            return redirect('subsidycartdisplay')
    else:        
        form =  paymentForm()
    return render(request,'payment.html',{'form':form})
@user_required("farmer")
def doubt(request):
    id=request.session.get('farmer_id')
    user=Farmer.objects.get(login_id=id)
   
    if request.method == 'POST':
        form = doubtForm(request.POST)
        if form.is_valid():
            a= form.save(commit=False)
            a.user_id=user
            a.save()
            messages.success(request,"data entered successfully!!")
            return redirect('farmerpage')
    else:         
        form = doubtForm()
    return render(request,'doubt.html',{'form': form}) 
@user_required("farmer")
def doubtedit(request):
    
    data = doubts.objects.all()
    return render(request, 'doubtedit.html', {'data':data}) 
                       
@user_required("farmer")
def doubtupdate(request,id):
    id=get_object_or_404(doubts,id=id)
    if request.method == 'POST':
        form = doubtForm(request.POST,instance=id)
        if form.is_valid():
            form.save()
            return redirect('doubtedit')
    else:         
        form =doubtForm(instance=id)
    return render(request,'doubtupdate.html',{'form': form})   
@user_required("government")
def doubtdisplay(request):
    
    data = doubts.objects.all()
    return render(request, 'doubtdisplay.html', {'data':data}) 
@user_required("government")
def doubtreply(request,id):
    id=get_object_or_404(doubts,id=id)
    if request.method == 'POST':
        form = repliedForm(request.POST,instance=id)
        if form.is_valid():
            form.save()
            return redirect('doubtdisplay')
    else:         
        form =repliedForm(instance=id)
    return render(request,'doubtreply.html',{'form': form}) 
@user_required("farmer")
def doubtdelete(request, id):
    data = get_object_or_404(doubts, id=id)
    data.delete()
    return redirect('doubtedit') 
@user_required("farmer")
def verify(request):
    id=request.session.get('farmer_id')
    user=Farmer.objects.get(login_id=id)

    if request.method == 'POST':
        form = verificationForm(request.POST,request.FILES)
        if form.is_valid():
            a= form.save(commit=False)
            a.farmer_id=user
            a.save()
            messages.success(request,"data entered successfully!!")
            return redirect('verify')
    else:         
        form = verificationForm()
    return render(request,'verify.html',{'form': form}) 
@user_required("government")
def verifydisplay(request):
    
    data = verification.objects.all()
    return render(request, 'verifydisplay.html', {'data':data}) 

def approve(request,id):
    farmer=verification.objects.get(id=id)
    farmer.eligible_status=1
    farmer.save()
    return redirect('verifydisplay')


def reject(request,id):
    c=verification.objects.get(id=id)
    c.eligible_status=2
    c.save()
    return redirect('verifydisplay')

@user_required("government")
def notify(request):
    if request.method == 'POST':
        form = notificationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"data entered successfully!!")
            return redirect('notify')
    else:         
        form = notificationForm()
    return render(request,'notify.html',{'form': form})
@user_required("government")
def notifyedit(request):
    
    data = notification.objects.all()
    return render(request, 'notifyedit.html', {'data':data}) 
@user_required("government")
def notifydelete(request, id):

    data = get_object_or_404(notification, id=id)
    data.delete()
    return redirect('notifyedit')     
@user_required("farmer")
def notifydisplay(request):
    
    data = notification.objects.all().order_by('-current_date')
    return render(request, 'notifydisplay.html', {'data':data}) 
@user_required("government")
def notifyupdate(request,id):
    admin =get_object_or_404(notification,id=id)
    if request.method == 'POST':
        form = notificationForm(request.POST,instance=admin)
        if form.is_valid():
            form.save()
            return redirect('notifyedit')
    else:         
        form =notificationForm(instance=admin)
    return render(request,'notifyupdate.html',{'form': form})
@user_required("farmer")
def statusdisplay(request):

    id=request.session.get('farmer_id')
    user=Farmer.objects.get(login_id=id)
    data = verification.objects.filter(farmer_id=user)
    
    return render(request, 'status.html', {'data':data})
    





CROP_SUITABILITY = {
    # Grains
    'Wheat': {'ph_range': (6.0, 7.5), 'temp_range': (10, 25), 'moisture_min': 30, 'NPK': (120, 60, 40)},
    'Rice': {'ph_range': (5.5, 7.0), 'temp_range': (20, 37), 'moisture_min': 60, 'NPK': (100, 50, 50)},
    'Maize': {'ph_range': (5.8, 7.2), 'temp_range': (18, 27), 'moisture_min': 40, 'NPK': (150, 75, 60)},
    'Barley': {'ph_range': (6.0, 8.0), 'temp_range': (12, 25), 'moisture_min': 35, 'NPK': (90, 60, 40)},
    'Millet': {'ph_range': (5.0, 7.5), 'temp_range': (20, 30), 'moisture_min': 25, 'NPK': (80, 40, 30)},

    # Vegetables
    'Tomato': {'ph_range': (5.5, 7.5), 'temp_range': (18, 27), 'moisture_min': 50, 'NPK': (120, 80, 60)},
    'Potato': {'ph_range': (5.0, 6.5), 'temp_range': (15, 25), 'moisture_min': 45, 'NPK': (100, 50, 80)},
    'Carrot': {'ph_range': (5.5, 7.0), 'temp_range': (15, 20), 'moisture_min': 40, 'NPK': (90, 50, 40)},
    'Cabbage': {'ph_range': (6.0, 7.5), 'temp_range': (15, 20), 'moisture_min': 50, 'NPK': (110, 70, 50)},
    'Spinach': {'ph_range': (6.0, 7.5), 'temp_range': (15, 25), 'moisture_min': 55, 'NPK': (100, 60, 50)},
    'Onion': {'ph_range': (6.0, 7.0), 'temp_range': (12, 24), 'moisture_min': 30, 'NPK': (80, 50, 40)},
    
    # Fruits
    'Apple': {'ph_range': (5.0, 6.5), 'temp_range': (15, 25), 'moisture_min': 60, 'NPK': (90, 60, 80)},
    'Banana': {'ph_range': (5.5, 7.0), 'temp_range': (22, 30), 'moisture_min': 75, 'NPK': (200, 80, 250)},
    'Mango': {'ph_range': (5.5, 7.5), 'temp_range': (24, 30), 'moisture_min': 50, 'NPK': (150, 100, 150)},
    'Strawberry': {'ph_range': (5.5, 6.5), 'temp_range': (15, 22), 'moisture_min': 60, 'NPK': (100, 50, 60)},
    'Pineapple': {'ph_range': (4.5, 6.5), 'temp_range': (22, 32), 'moisture_min': 65, 'NPK': (120, 80, 100)},
    'Grapes': {'ph_range': (5.5, 7.0), 'temp_range': (20, 30), 'moisture_min': 40, 'NPK': (90, 60, 50)},

    # Pulses (Legumes)
    'Lentils': {'ph_range': (6.0, 7.5), 'temp_range': (15, 25), 'moisture_min': 35, 'NPK': (50, 40, 30)},
    'Chickpeas': {'ph_range': (5.5, 7.0), 'temp_range': (15, 25), 'moisture_min': 30, 'NPK': (60, 40, 50)},
    'Peas': {'ph_range': (6.0, 7.5), 'temp_range': (12, 22), 'moisture_min': 45, 'NPK': (70, 40, 60)},
    'Beans': {'ph_range': (6.0, 7.5), 'temp_range': (15, 25), 'moisture_min': 40, 'NPK': (80, 50, 70)},

    # Cash Crops
    'Sugarcane': {'ph_range': (6.5, 7.5), 'temp_range': (21, 30), 'moisture_min': 50, 'NPK': (150, 80, 100)},
    'Cotton': {'ph_range': (5.8, 8.0), 'temp_range': (21, 30), 'moisture_min': 35, 'NPK': (120, 60, 90)},
    'Tea': {'ph_range': (4.5, 6.0), 'temp_range': (20, 30), 'moisture_min': 60, 'NPK': (110, 90, 70)},
    'Coffee': {'ph_range': (5.5, 6.5), 'temp_range': (18, 24), 'moisture_min': 50, 'NPK': (120, 80, 90)},

    # Nuts
    'Peanuts': {'ph_range': (5.5, 7.0), 'temp_range': (22, 30), 'moisture_min': 30, 'NPK': (60, 40, 70)},
    'Almonds': {'ph_range': (6.0, 7.5), 'temp_range': (18, 30), 'moisture_min': 25, 'NPK': (80, 50, 60)},
    'Cashew': {'ph_range': (5.0, 6.5), 'temp_range': (24, 32), 'moisture_min': 40, 'NPK': (70, 50, 60)},

    # Root Crops
    'Sweet Potato': {'ph_range': (5.5, 6.5), 'temp_range': (21, 29), 'moisture_min': 50, 'NPK': (80, 40, 70)},
    'Yam': {'ph_range': (5.0, 6.5), 'temp_range': (22, 30), 'moisture_min': 55, 'NPK': (90, 50, 80)},

    # Herbs
    'Basil': {'ph_range': (6.0, 7.5), 'temp_range': (18, 30), 'moisture_min': 40, 'NPK': (60, 40, 50)},
    'Mint': {'ph_range': (5.5, 7.5), 'temp_range': (15, 30), 'moisture_min': 50, 'NPK': (70, 50, 60)},
    'Coriander': {'ph_range': (6.2, 6.8), 'temp_range': (17, 27), 'moisture_min': 45, 'NPK': (50, 40, 60)},
}

def check_suitable_crops(data):
    crop_results = []

    for crop, conditions in CROP_SUITABILITY.items():
        ph_min, ph_max = conditions['ph_range']
        temp_min, temp_max = conditions['temp_range']
        moisture_min = conditions['moisture_min']
        ideal_n, ideal_p, ideal_k = conditions.get('NPK', (0, 0, 0))

        if (ph_min <= data['ph'] <= ph_max and
            temp_min <= data['temperature'] <= temp_max and
            data['moisture'] >= moisture_min and
            data['nitrogen'] >= ideal_n and
            data['phosphorus'] >= ideal_p and
            data['potassium'] >= ideal_k):

            # Simple yield estimation (out of 100)
            yield_score = 100

            # PH penalty
            ph_ideal = (ph_min + ph_max) / 2
            yield_score -= abs(data['ph'] - ph_ideal) * 5

            # Temperature penalty
            temp_ideal = (temp_min + temp_max) / 2
            yield_score -= abs(data['temperature'] - temp_ideal) * 2

            # Moisture penalty
            yield_score -= max(0, (moisture_min - data['moisture']) * 1.5)

            # NPK penalty
            yield_score -= abs(data['nitrogen'] - ideal_n) * 0.1
            yield_score -= abs(data['phosphorus'] - ideal_p) * 0.1
            yield_score -= abs(data['potassium'] - ideal_k) * 0.1

            yield_score = max(0, round(yield_score))  # Clamp to 0+

            crop_results.append({'name': crop, 'estimated_yield': yield_score})

    return crop_results


@user_required("farmer")
def enter_soil_data(request):
    form = SoilDataForm()
    crop_results = None

    if request.method == "POST":
        form = SoilDataForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            crop_results = check_suitable_crops(data)
    
    return render(request, 'soil_data.html', {'form': form, 'crop_results': crop_results})

from django.http import JsonResponse
import requests



API_KEY = "719d444418ce344cf236e9fd9f4614e0"  # Replace with your OpenWeatherMap API key


# API_KEY = "your_new_api_key"
@user_required("farmer")
def get_weather(request):
    lat = request.GET.get('lat')
    lon = request.GET.get('lon')

    if not lat or not lon:
        return JsonResponse({"error": "Latitude or longitude missing"}, status=400)

    weather_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    uv_url = f"https://api.openweathermap.org/data/2.5/uvi?lat={lat}&lon={lon}&appid={API_KEY}"

    try:
        # Get weather data
        weather_response = requests.get(weather_url)
        weather_response.raise_for_status()
        weather_data = weather_response.json()

        # Get UV index data
        uv_response = requests.get(uv_url)
        uv_response.raise_for_status()
        uv_data = uv_response.json()

        # Prepare response
        weather_info = {
            "temperature": weather_data["main"]["temp"],
            "humidity": weather_data["main"]["humidity"],
            "pressure": weather_data["main"]["pressure"],
            "weather": weather_data["weather"][0]["description"],
            "wind_speed": weather_data["wind"]["speed"],
            "uv_index": uv_data.get("value", "N/A")  # UV index may not always be available
        }

        return JsonResponse(weather_info)

    except requests.exceptions.RequestException as e:
        return JsonResponse({"error": f"Weather API error: {str(e)}"}, status=500)

@user_required("farmer")
def weather(request):
    return render(request, 'liveweather.html')

from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
@user_required("farmer")
def upload_image(request):
    if request.method == 'POST':
        form = LeafImageForm(request.POST, request.FILES)
        if form.is_valid():
            image_file = request.FILES['image']  # Get uploaded file
            file_path = os.path.join('media/uploads', image_file.name)  # Save path

            # Save file manually
            file_name = default_storage.save(file_path, ContentFile(image_file.read()))

            # Get full path
            full_file_path = default_storage.path(file_name)

            # Predict disease
            prediction = predict_disease(full_file_path)
            fertilizer = DISEASE_FERTILIZER_MAPPING.get(prediction, "No specific fertilizer recommendation.")

            return render(request, 'upload.html', {'form': form, 'prediction': prediction, 'fertilizer': fertilizer})

    else:
        form = LeafImageForm()
    
    return render(request, 'upload.html', {'form': form})