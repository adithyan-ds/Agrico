from django.db import models

# Create your models here.
class Logintable(models.Model):
     email = models.EmailField(unique=True)
     password = models.CharField(max_length=100)
     usertype = models.CharField(max_length=15)

class Farmer(models.Model):
     name = models.CharField(max_length=100)
     address = models.CharField(max_length=100)
     gender = models.CharField(max_length=100)
     district = models.CharField(max_length=100)
     city = models.CharField(max_length=100)
     contact = models.CharField(max_length=15)
     login_id=models.ForeignKey('Logintable',on_delete=models.CASCADE)

class Public(models.Model):
     name = models.CharField(max_length=100)
     contact = models.CharField(max_length=15)
     login_id=models.ForeignKey('Logintable',on_delete=models.CASCADE)

class product(models.Model):
     product_name= models.CharField(max_length=100)
     img=models.FileField(upload_to="images/")
     quantity=models.IntegerField()
     category = models.CharField(max_length=100)
     description = models.CharField(max_length=100)
     login_id=models.ForeignKey('Logintable',on_delete=models.CASCADE)
     price = models.CharField(max_length=100)

class cart(models.Model):
      product_id = models.ForeignKey('product',on_delete=models.CASCADE)
      public_login_id=models.ForeignKey('Logintable',on_delete=models.CASCADE)
      quantity =models.IntegerField(default=1)
      status = models.IntegerField(default=0)
      current_date=models.DateField(auto_now_add=True)
      total_amount=models.IntegerField()
      

class payment(models.Model):
     user_id=models.ForeignKey('Logintable',on_delete=models.CASCADE)
     cart=models.ForeignKey('Cart',on_delete=models.CASCADE,null=True)

     holder_name =models.CharField(max_length=100)
     card_number=models.CharField(max_length=100)
     cvv=models.CharField(max_length=100)
     
     expiry_date=models.CharField(max_length=100)
     amount=models.CharField(max_length=100)
     current_date=models.DateField(auto_now_add=True)


class alert(models.Model):
     
      messages = models.CharField(max_length=300)
      current_date=models.DateField(auto_now_add=True)

class complaints(models.Model):
      user_id=models.ForeignKey('Public',on_delete=models.CASCADE)
      complaints = models.TextField(max_length=1000)
      reply = models.TextField(max_length=1000,null=True)
      current_date=models.DateField(auto_now_add=True)

class subsidyproduct(models.Model):
     product_name= models.CharField(max_length=100)
     img=models.FileField(upload_to="images/")
     category = models.CharField(max_length=100)
     description = models.CharField(max_length=100)
     price = models.CharField(max_length=100)

class subsidycart(models.Model):
      product_id = models.ForeignKey('subsidyproduct',on_delete=models.CASCADE)
      farmer_id=models.ForeignKey('Farmer',on_delete=models.CASCADE)
      quantity =models.IntegerField(default=1)
      status = models.IntegerField(default=0)
      current_date=models.DateField(auto_now_add=True)
      total_amount=models.IntegerField()

class doubts(models.Model):
      user_id=models.ForeignKey('Farmer',on_delete=models.CASCADE)
      questions = models.TextField(max_length=300)
      reply = models.TextField(max_length=300,null=True)
      current_date=models.DateField(auto_now_add=True) 

class verification(models.Model):
      farmer_id=models.ForeignKey('Farmer',on_delete=models.CASCADE)
      aadhaar_no =models.IntegerField()
      ration_card=models.FileField(upload_to="images/")
      land_address = models.TextField(max_length=60)
      dimensions = models.CharField(max_length=100)
      current_date=models.DateField(auto_now_add=True)
      eligible_status = models.IntegerField(default=0)
      

class notification(models.Model):
     
      messages = models.CharField(max_length=100)
      current_date=models.DateField(auto_now_add=True)
          