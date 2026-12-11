from django.db import models
from adminapp.models import Room,Bed



class User(models.Model):
  username = models.CharField(max_length=200)
  email = models.EmailField(unique=True)
  phone = models.CharField(max_length=50)
  password = models.CharField(max_length=200)
  
  def __str__(self):
    return self.username
  
class UserProfile(models.Model):
  user = models.OneToOneField(User,on_delete=models.CASCADE)
  city = models.CharField(max_length=100)
  pincode = models.CharField(max_length=50)
  state = models.CharField(max_length=100)
  country = models.CharField(max_length=100)
  address = models.TextField()
  bio = models.TextField()
  aadhar_no = models.BigIntegerField()
  aadhar_image = models.ImageField(upload_to="proof/")
  profile_pic = models.ImageField(upload_to="users/")
  
  def __str__(self):
    return f"{self.user.username} Profile"

class Booking(models.Model):
  user = models.ForeignKey(User,on_delete=models.CASCADE)
  room = models.ForeignKey(Room,on_delete=models.CASCADE)
  bed_no = models.CharField(max_length=10)
  booking_date = models.DateField(auto_now_add=True)
  status = models.CharField(max_length=100,default="Pending") 
  
  def __str__(self):
    return f"{self.user.username} -{self.room.room_no} - {self.bed_no}"

class Complaint(models.Model):
  user = models.ForeignKey(User,on_delete=models.CASCADE)
  title = models.CharField(max_length=200)
  description = models.TextField()
  complaint_date = models.DateField(auto_now_add=True)
  status = models.CharField(max_length=100,default="not resolved")
  
  def __str__(self):
    return f"{self.user.username} Made Complaint"

class FoodMenu(models.Model):
    day = models.CharField(max_length=20, unique=True)
    breakfast = models.TextField()
    lunch = models.TextField()
    dinner = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Menu for {self.day}"

class Notice(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class Fee(models.Model):
    resident = models.ForeignKey(User, on_delete=models.CASCADE)
    month = models.CharField(max_length=50) 
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    due_date = models.DateField()
    status = models.CharField(max_length=20, default="Pending") 
    paid_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.resident.username} - {self.month} - {self.status}"
