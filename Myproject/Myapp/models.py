from django.db import models
from datetime import datetime
# Create your models here.


class usermanagement(models.Model):
    uid=models.AutoField(primary_key=True)
    uname=models.CharField(max_length=255)
    uemail=models.EmailField()
    upassword=models.IntegerField()
    ucpassword=models.IntegerField()
    unumber=models.IntegerField()
    uaddress=models.CharField(max_length=255)
    ucity=models.CharField(max_length=255,default='Unknown')
    urole=models.CharField(max_length=255)

    def __str__(self):
        return self.uname
    
class EnquiryManagement(models.Model):
    eid = models.AutoField(primary_key=True)
    ename = models.CharField(max_length=255)             # Name of the person enquiring
    eemail = models.EmailField()                          # Email ID
    ephone = models.IntegerField()              # Phone number
    event_type = models.CharField(max_length=255)         # e.g., Wedding, Corporate, Birthday
    event_date = models.DateField()                       # Proposed event date
    number_of_guests = models.IntegerField()              # Expected guest count
    budget = models.DecimalField(max_digits=10, decimal_places=2)  # Budget
    message = models.TextField(blank=True, null=True)     # Additional details or queries
    status = models.CharField(max_length=50, default="Pending")    # Pending / In Progress / Resolved
    enquiry_date = models.DateTimeField(default=datetime.now)     

    def __str__(self):
        return self.ename
    
class engagementevent(models.Model):
    enid = models.AutoField(primary_key=True)
    enname = models.CharField(max_length=255)
    enphone = models.IntegerField(null=True, blank=True)
    enguest = models.IntegerField(null=True, blank=True)      # <-- make nullable
    enstatus = models.CharField(max_length=255, null=True, blank=True)
    endate = models.DateField(null=True, blank=True)
    enphoto = models.ImageField(upload_to='eventphotos', null=True, blank=True)
    enrequired=models.CharField(max_length=255)
    enamount = models.IntegerField(null=True, blank=True)
    encountry=models.CharField(max_length=255)
    encity=models.CharField(max_length=255)
    enaddress=models.CharField(max_length=255)
    enfamount = models.IntegerField(null=True, blank=True,default=None)
    eneventname=models.CharField(max_length=255)

    def __str__(self):
        return self.enname

class Mehndievents(models.Model):
    mid=models.AutoField(primary_key=True)
    mname=models.CharField(max_length=255)
    mphone=models.IntegerField()
    mguest=models.IntegerField()
    mstatus=models.CharField(max_length=255)
    mdate=models.DateField()
    mphoto=models.ImageField(upload_to='eventphotos')
    mrequired=models.CharField(max_length=255)
    mamount=models.IntegerField()
    mfamount=models.IntegerField()
    mcity=models.CharField(max_length=255)
    mcountry=models.CharField(max_length=255)
    maddress=models.CharField(max_length=255)
    meventname=models.CharField(max_length=255)

    def __str__(self):
        return self.mname
    
class Haldievents(models.Model):
    hid = models.AutoField(primary_key=True)
    hname = models.CharField(max_length=255)
    hphone = models.IntegerField(null=True, blank=True)
    hguest = models.IntegerField(null=True, blank=True)      # <-- make nullable
    hstatus = models.CharField(max_length=255, null=True, blank=True)
    hdate = models.DateField(null=True, blank=True)
    hphoto = models.ImageField(upload_to='eventphotos', null=True, blank=True)
    hrequired=models.CharField(max_length=255)
    hamount = models.IntegerField(null=True, blank=True)
    hfamount = models.IntegerField()
    hcountry=models.CharField(max_length=255)
    hcity=models.CharField(max_length=255)
    haddress=models.CharField(max_length=255)
    heventname=models.CharField(max_length=255)

    def __str__(self):
        return self.hname
    
class Marriageevent(models.Model):
    mid = models.AutoField(primary_key=True)
    mname = models.CharField(max_length=255)
    mphone = models.IntegerField(null=True, blank=True)
    mguest = models.IntegerField(null=True, blank=True)      # <-- make nullable
    mstatus = models.CharField(max_length=255, null=True, blank=True)
    mdate = models.DateField(null=True, blank=True)
    mphoto = models.ImageField(upload_to='eventphotos', null=True, blank=True)
    mrequired=models.CharField(max_length=255)
    mamount = models.IntegerField(null=True, blank=True)
    mfamount = models.IntegerField()
    mcountry=models.CharField(max_length=255)
    mcity=models.CharField(max_length=255)
    maddress=models.CharField(max_length=255)
    meventname=models.CharField(max_length=255)

    def __str__(self):
        return self.mname
    
class Receiptionevent(models.Model):
    rid = models.AutoField(primary_key=True)
    rname = models.CharField(max_length=255)
    rphone = models.IntegerField(null=True, blank=True)
    rguest = models.IntegerField(null=True, blank=True)      # <-- make nullable
    rstatus = models.CharField(max_length=255, null=True, blank=True)
    rdate = models.DateField(null=True, blank=True)
    rphoto = models.ImageField(upload_to='eventphotos', null=True, blank=True)
    rrequired=models.CharField(max_length=255)
    ramount = models.IntegerField(null=True, blank=True)
    rfamount = models.IntegerField()
    rcountry=models.CharField(max_length=255)
    rcity=models.CharField(max_length=255)
    raddress=models.CharField(max_length=255)
    reventname=models.CharField(max_length=255)

    def __str__(self):
        return self.rname
    
class Anniversaryevent(models.Model):    
    aid = models.AutoField(primary_key=True)
    aname = models.CharField(max_length=255)
    aphone = models.IntegerField(null=True, blank=True)
    aguest = models.IntegerField(null=True, blank=True)      # <-- make nullable
    astatus = models.CharField(max_length=255, null=True, blank=True)
    adate = models.DateField(null=True, blank=True)
    aphoto = models.ImageField(upload_to='eventphotos', null=True, blank=True)
    arequired=models.CharField(max_length=255)
    aamount = models.IntegerField(null=True, blank=True)
    afamount = models.IntegerField()
    acountry=models.CharField(max_length=255)
    acity=models.CharField(max_length=255)
    aaddress=models.CharField(max_length=255)
    aeventname=models.CharField(max_length=255)

    def __str__(self):
        return self.aname
    

class Birthdays(models.Model):
    bid = models.AutoField(primary_key=True)
    bname = models.CharField(max_length=255)
    bphone = models.IntegerField(null=True, blank=True)
    bguest = models.IntegerField(null=True, blank=True)      # <-- make nullable
    bstatus = models.CharField(max_length=255, null=True, blank=True)
    bdate = models.DateField(null=True, blank=True)
    bphoto = models.ImageField(upload_to='eventphotos', null=True, blank=True)
    brequired=models.CharField(max_length=255)
    bamount = models.IntegerField(null=True, blank=True)
    bfamount = models.IntegerField()
    bcountry=models.CharField(max_length=255)
    bcity=models.CharField(max_length=255)
    baddress=models.CharField(max_length=255)
    beventname=models.CharField(max_length=255)

    def __str__(self):
        return self.bname
    
class Nameceremonys(models.Model):
    nid = models.AutoField(primary_key=True)
    nname = models.CharField(max_length=255)
    nphone = models.IntegerField(null=True, blank=True)
    nguest = models.IntegerField(null=True, blank=True)      # <-- make nullable
    nstatus = models.CharField(max_length=255, null=True, blank=True)
    ndate = models.DateField(null=True, blank=True)
    nphoto = models.ImageField(upload_to='eventphotos', null=True, blank=True)
    nrequired=models.CharField(max_length=255)
    namount = models.IntegerField(null=True, blank=True)
    nfamount = models.IntegerField()
    ncountry=models.CharField(max_length=255)
    ncity=models.CharField(max_length=255)
    naddress=models.CharField(max_length=255)
    neventname=models.CharField(max_length=255)

    def __str__(self):
        return self.nname
    
class Babyshowers(models.Model):
    bid = models.AutoField(primary_key=True)
    bname = models.CharField(max_length=255)
    bphone = models.IntegerField(null=True, blank=True)
    bguest = models.IntegerField(null=True, blank=True)      # <-- makenullable
    bstatus = models.CharField(max_length=255, null=True, blank=True)
    bdate = models.DateField(null=True, blank=True)
    bphoto = models.ImageField(upload_to='eventphotos', null=True, blank=True)
    brequired=models.CharField(max_length=255)
    bamount = models.IntegerField(null=True, blank=True)
    bfamount = models.IntegerField()
    bcountry=models.CharField(max_length=255)
    bcity=models.CharField(max_length=255)
    baddress=models.CharField(max_length=255)
    beventname=models.CharField(max_length=255)

    def __str__(self):
        return self.bname
    

  
class ContactUs(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    description= models.CharField(max_length=255)
    phone = models.IntegerField(null=True, blank=True)
    eventname=models.CharField(max_length=255)
    email=models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Payment(models.Model):
    name = models.CharField(max_length=255)
    event_type = models.CharField(max_length=100)
    event_name = models.CharField(max_length=255)
    famount = models.PositiveIntegerField()
    received_amount = models.PositiveIntegerField()
    pending_amount = models.PositiveIntegerField()
    payment_date = models.DateField(auto_now_add=True)
