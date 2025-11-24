from django import forms
from .models import *



class FarmerForm(forms.ModelForm):
    gender_choices = (
       ('M','male'),
       ('F','female'),
       ('O','other'),
    )
    
    district_choices = (
       ('','--select--'),
       ('Thiruvanathapuram','Thiruvanathapuram'),
       ('Kollam','Kollam'),
       ('Alappuzha','Alappuzha'),
       ('Pathanamthitta','Pathanamthitta'),
       ('Kottayam','Kottayam'),
       ('Idukki','Idukki'),
       ('Ernakulam','Ernakulam'),
       ('Thrissur','Thrissur'),
       ('Palakkad','Palakkad'),
       ('Malappuram','Malappuram'),
       ('Kozhikode','Kozhikode'),
       ('Wayanad','Wayanad'),
       ('Kannur','Kannur'),
       ('Kasargod','Kasargod'),
    )
    gender=forms.ChoiceField(choices=gender_choices,widget=forms.RadioSelect())
    district=forms.ChoiceField(choices=district_choices,widget=forms.Select())
    class Meta:
        model=Farmer
        fields=['name','address','gender','district','city','contact']

class Loginform(forms.ModelForm):
    class Meta:
        model=Logintable
        fields=['email','password']

class Customloginform(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

class publicprofileeditform(forms.ModelForm):
    class Meta:
        model=Logintable
        fields=['email',]

class PublicForm(forms.ModelForm):
    class Meta:
        model=Public
        fields=['name','contact']  

class farmerprofileeditform(forms.ModelForm):
    class Meta:
        model=Logintable
        fields=['email',]     
class ProductForm(forms.ModelForm):
        class Meta:
            model=product
            fields=['product_name','img','quantity','category','description','price']
class quantityForm(forms.ModelForm):
        class Meta:
            model=cart
            fields=['quantity']
class paymentForm(forms.ModelForm):
        class Meta:
            model=payment
            fields=['holder_name','card_number','cvv','expiry_date']
class alertForm(forms.ModelForm):
        class Meta:
            model=alert
            fields=['messages']

class complaintForm(forms.ModelForm):
        class Meta:
            model=complaints
            fields=['complaints']

class replyForm(forms.ModelForm):
        class Meta:
            model=complaints
            fields=['reply'] 

class subsidyproductForm(forms.ModelForm):
        class Meta:
            model=subsidyproduct
            fields=['product_name','img','category','description','price']   

class subsidyquantityForm(forms.ModelForm):
        class Meta:
            model=subsidycart
            fields=['quantity']  

class doubtForm(forms.ModelForm):
        class Meta:
            model=doubts
            fields=['questions']   

class repliedForm(forms.ModelForm):
        class Meta:
            model=doubts
            fields=['reply'] 

class verificationForm(forms.ModelForm):
    class Meta:
        model=verification
        fields=['aadhaar_no','ration_card','land_address','dimensions'] 

class notificationForm(forms.ModelForm):
        class Meta:
            model=notification
            fields=['messages']    

class SoilDataForm(forms.Form):
    ph = forms.FloatField(label="pH Level", min_value=0, max_value=14)
    temperature = forms.FloatField(label="Temperature (°C)")
    moisture = forms.FloatField(label="Moisture (%)")
    nitrogen = forms.FloatField(label="Nitrogen (mg/kg)")
    phosphorus = forms.FloatField(label="Phosphorus (mg/kg)")
    potassium = forms.FloatField(label="Potassium (mg/kg)")

class LeafImageForm(forms.Form):
    image = forms.ImageField()