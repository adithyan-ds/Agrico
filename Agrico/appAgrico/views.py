from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .forms import * 
# Create your views here.

def landingpage(request):
    return render(request,'landing.html') 
def farmerpage(request):
    return render(request,'farmer.html')
def publicpage(request):
    return render(request,'public.html')
def governmentpage(request):
    return render(request,'government.html')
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
                        return redirect('farmerpage')
                    elif user.usertype=='public':
                        request.session['public_id']=user.id
                        return redirect('publicpage')
                    elif user.usertype=='admin':
                        request.session['admin_id']=user.id
                        return redirect('adminpage')
                    elif user.usertype=='government':
                        request.session['government_id']=user.id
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

def farmerprofile(request):
    farmer_id=request.session.get('farmer_id')
    if farmer_id:
        farmer =get_object_or_404(Farmer,login_id=farmer_id)
    else:
        farmer = request.user.farmer
    return render(request,'farmerprofile.html',{'farmer':farmer}) 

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

def publicprofile(request):
    public_id=request.session.get('public_id')
    if public_id:
        public =get_object_or_404(Public,login_id=public_id)
    else:
        public = request.user.public
    return render(request,'publicprofile.html',{'public':public})  
     
  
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

def productedit(request):
    user = product.objects.all()
    return render(request, 'productedit.html', {'user': user})          

def productdelete(request, id):
    data = get_object_or_404(product, id=id)
    data.delete()
    return redirect('productedit') 
def productupdate(request,id):
    user =get_object_or_404(product,id=id)
    print("HG")

    if request.method == 'POST':
        form = ProductForm(request.POST,request.FILES,instance=user)
        print(form)
        if form.is_valid():
            form.save()
            return redirect('productedit')
    else:         
        form =ProductForm(instance=user)
    return render(request,'productupdate.html',{'form': form}) 



def farmerlist(request):
    data=Farmer.objects.all()
    return render(request,'farmerlist.html',{'data':data}) 
def productdisplay(request):
    
    data = product.objects.all()
    return render(request, 'productdisplay.html', {'data':data}) 
def publiclist(request):
    data=Public.objects.all()
    return render(request,'publiclist.html',{'data':data})    

# direct('farmerlist')  def farmertdelete(request, id):
#     data = get_object_or_404(Logintable, id=id)
#     data.delete()
#     return re

def addtocart(request,id):
    productdata=get_object_or_404(product,id=id)
    id1=request.session.get('public_id')
    user=Logintable.objects.get(id=id1)
    data=cart.objects.create(product_id=productdata,public_login_id= user,total_amount=productdata.price)
    messages.success(request," successfully added to cart !!")

    return redirect('productdisplay')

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
                
def cartdelete(request, id):
    data = get_object_or_404(cart, id=id)
    data.delete()
    return redirect('cartdisplay')        
            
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

def buyedproduct(request):
    id=request.session.get('public_id')
    if not id:
        return redirect('login')
    user=Logintable.objects.get(id=id)
    data = cart.objects.filter(public_login_id=user,status=1)
    return render(request, 'buyedproduct.html', {'data':data})
 
def productcancel(request,id):
    data=cart.objects.get(id=id)
    data.status=2
    data.save()
    messages.success(request,"Order Cancelled!!")
    return redirect('buyedproduct')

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

def alertedit(request):
    
    data = alert.objects.all()
    return render(request, 'alertedit.html', {'data':data}) 
 
def alertdelete(request, id):
    data = get_object_or_404(alert, id=id)
    data.delete()
    return redirect('alertdisplay')     

def alertdisplay(request):
    
    data = alert.objects.all().order_by('-current_date')
    return render(request, 'alertdisplay.html', {'data':data})    
    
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

def requests(request):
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

def complaintsedit(request):
    
    data = complaints.objects.all()
    return render(request, 'complaintedit.html', {'data':data}) 
                       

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
     
def complaintdisplay(request):
    
    data = complaints.objects.all()
    return render(request, 'complaintdisplay.html', {'data':data}) 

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
def complaintdelete(request, id):
    data = get_object_or_404(complaints, id=id)
    data.delete()
    return redirect('complaintsedit') 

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

def subsidyproductedit(request):
     data = subsidyproduct.objects.all()
     return render(request, 'subsidyproductedit.html', {'data':data})
def subsidyproductdelete(request, id):
    data = get_object_or_404(subsidyproduct, id=id)
    data.delete()
    return redirect('subsidyproductedit')  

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

def subsidyproductdisplay(request):
    
    data = subsidyproduct.objects.all()
    return render(request, 'subsidyproductdisplay.html', {'data':data}) 


def subsidyaddtocart(request,id):
    productdata=get_object_or_404(subsidyproduct,id=id)
    logid=request.session.get('farmer_id')
    farmerdata=Farmer.objects.get(login_id=logid)
    subsidycart.objects.create(product_id=productdata,farmer_id= farmerdata,total_amount=productdata.price)
    messages.success(request," successfully added to cart !!")

    return redirect('subsidyproductdisplay')

def subsidycartdisplay(request):
    id=request.session.get('farmer_id')
    farmerdata=Farmer.objects.get(login_id=id)
    data = subsidycart.objects.filter(farmer_id=farmerdata,status=0)
    print(data)
    totalprice = sum(float(d.total_amount) for d in data )
    return render(request, 'subsidycart.html', {'data':data,'totalprice':totalprice})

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

def subsidycartdelete(request, id):
    data = get_object_or_404(subsidycart, id=id)
    data.delete()
    return redirect('subsidycartdisplay')  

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

def doubtedit(request):
    
    data = doubts.objects.all()
    return render(request, 'doubtedit.html', {'data':data}) 
                       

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
     
def doubtdisplay(request):
    
    data = doubts.objects.all()
    return render(request, 'doubtdisplay.html', {'data':data}) 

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
def doubtdelete(request, id):
    data = get_object_or_404(doubts, id=id)
    data.delete()
    return redirect('doubtedit') 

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

def notifyedit(request):
    
    data = notification.objects.all()
    return render(request, 'notifyedit.html', {'data':data}) 
 
def notifydelete(request, id):

    data = get_object_or_404(notification, id=id)
    data.delete()
    return redirect('notifydisplay')     

def notifydisplay(request):
    
    data = notification.objects.all().order_by('-current_date')
    return render(request, 'notifydisplay.html', {'data':data}) 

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

def statusdisplay(request):

    id=request.session.get('farmer_id')
    user=Farmer.objects.get(login_id=id)
    data = verification.objects.filter(farmer_id=user)
    
    return render(request, 'status.html', {'data':data})
    





