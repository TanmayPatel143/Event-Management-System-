from django.shortcuts import render,redirect
from django.template.loader import get_template
from django.http import HttpResponse
from django.contrib.auth.models import User
import os
from django.conf import settings
from django.contrib import messages
from datetime import date,datetime,timedelta
from xhtml2pdf import pisa
from .models import *



# Create your views here.

def base(request):
    return render(request,'base.html')

def eventgallery(request):
    return render(request,'eventgallery.html')


def displaycontact(request):
    contactt=ContactUs.objects.all()
    
    return render(request,'admin/displaycontact.html',{'contactt':contactt})

def contact(request):
    if (request.method == 'POST'):
        name = request.POST['name']
        description= request.POST['description']
        phone = request.POST['phone']
        eventname = request.POST['eventname']
        email= request.POST['email']
        

           

        # Save the data
        contact = ContactUs(
          name=name,
          description=description,
          phone=phone,
          eventname=eventname,
          email=email
        )

        contact.save()
        messages.success(request, "contact details  saved successfully.")
        return redirect('/contact/')  
     
    
    return render(request, 'contact.html')

def about(request):
    return render(request,'about.html')

def marriageevent(request):
    return render(request,'marriageevent.html')

def anniversary(request):
    return render(request,'anniversary.html')

def birthdayparty(request):
    return render(request,'birthdayparty.html')

def namecaremony(request):
    return render(request,'namecaremony.html')


#admin side


def custom_login(request):
    if request.method == 'POST':
        uname = request.POST.get('uname')
        upassword = request.POST.get('upassword')

        try:
            user = usermanagement.objects.get(uname=uname)
            if user.upassword == upassword:
                # Save session
                request.session['uid'] = user.uid
                request.session['uname'] = user.uname
                request.session['urole'] = user.urole
                return redirect('/adminside/')
            else:
                return render(request, 'admin/login.html', {'error': 'Incorrect password'})
        except usermanagement.DoesNotExist:
            return render(request, 'admin/login.html', {'error': 'User does not exist'})

    return render(request, 'admin/login.html')

def logout_view(request):
    request.session.flush()
    return redirect('/login/')


def adminside(request):
    return render(request,'admin/base2.html')

def adminuser(request):
    um=usermanagement.objects.all()
    return render(request,'admin/usermanagement.html',{'um':um})

def adduser(request):
    if request.method=='POST':
        uname=request.POST['uname']
        uemail=request.POST['uemail']
        upassword=request.POST['upassword']
        ucpassword=request.POST['ucpassword']
        unumber=request.POST['unumber']
        uaddress=request.POST['uaddress']
        ucity=request.POST['city']
        urole=request.POST['urole']
        if(upassword!=ucpassword):
            messages.error(request,'please enter the password carefully')
            return redirect('/adduser/')
        user=usermanagement(uname=uname,uemail=uemail,upassword=upassword,ucpassword=ucpassword,unumber=unumber,uaddress=uaddress,ucity=ucity,urole=urole)
        user.save()
        return redirect('/usermanagement/')
    
    return render(request,'admin/adduser.html')

def updateuser(request,id):
    updatedata=usermanagement.objects.get(uid=id)
    if(request.method=='POST'):
        uname=request.POST['uname']
        uemail=request.POST['uemail']
        upassword=request.POST['upassword']
        ucpassword=request.POST['ucpassword']
        unumber=request.POST['unumber']
        uaddress=request.POST['uaddress']
        ucity=request.POST['city']
        urole=request.POST['urole']
        if(upassword!=ucpassword):
            messages.error(request,'please enter the password carefully')
            return redirect('/adduser/')
        user=usermanagement(uid=id,uname=uname,uemail=uemail,upassword=upassword,ucpassword=ucpassword,unumber=unumber,uaddress=uaddress,ucity=ucity,urole=urole)
        user.save()
        return redirect('/usermanagement/')
    return render(request,'admin/edituser.html',{'updatedata':updatedata})

def deleteuser(request,id):
    deleteuserdata=usermanagement.objects.get(uid=id)
    deleteuserdata.delete()
    return redirect('/usermanagement/')  

def change_profile(request):
    uid = request.session.get('uid')
    
    if not uid:
        return redirect('/login/')  # user not logged in

    try:
        user = usermanagement.objects.get(uid=uid)
    except usermanagement.DoesNotExist:
        return redirect('/login/')

    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        new_email = request.POST.get('uemail')

        # Check if old password is correct
        if str(user.upassword) != str(old_password):
            return render(request, 'admin/change_profile.html', {
                'user': user,
                'error': 'Old password is incorrect.'
            })

        # Update only email and password
        user.uemail = new_email
        user.upassword = new_password
        user.ucpassword = new_password
        user.save()

        return render(request, 'admin/change_profile.html', {
            'user': user,
            'success': 'Profile updated successfully.'
        })

    return render(request, 'admin/change_profile.html', {'user': user})

def adminenquiry(request):
    em=EnquiryManagement.objects.all()
    today = date.today()
    enquiry_count_today = EnquiryManagement.objects.filter(enquiry_date=today).count()

    return render(request,'admin/Enquiry.html',{'em':em,'enquiry_count_today': enquiry_count_today})

def addEnquiry(request):
    if(request.method=='POST'):
        ename=request.POST['ename']
        eemail=request.POST['eemail']
        ephone=request.POST['ephone']
        event_type=request.POST['event_type']
        event_date=request.POST['event_date']
        number_of_guests=request.POST['number_of_guests']
        budget=request.POST['budget']
        message=request.POST['message']
        status=request.POST['status']
        enquiry_date=request.POST['enquiry_date']
        
        enquiry=EnquiryManagement(ename=ename,eemail=eemail,ephone=ephone,event_type=event_type,event_date=event_date,number_of_guests=number_of_guests,budget=budget,message=message,status=status,enquiry_date=enquiry_date)
        enquiry.save()
        return redirect('/Enquiry/')
    
    today = date.today()
    today_str = today.isoformat()
    max_date = date(today.year + 2, 12, 31).isoformat()
        

    return render(request, 'admin/addEnquiry.html', {
        'today_date': today_str,
        'max_date': max_date
    })

def editenquirydata(request, id):
    enquiry = EnquiryManagement.objects.get(eid=id)

    if request.method == 'POST':
        ename = request.POST['ename']
        eemail = request.POST['eemail']
        ephone = request.POST['ephone']
        event_type = request.POST['event_type']
        event_date = request.POST['event_date']
        number_of_guests = request.POST['number_of_guests']
        budget = request.POST['budget']
        message = request.POST['message']
        status = request.POST['status']
        enquiry_date = request.POST['enquiry_date']
        enquiry=EnquiryManagement(eid=id,ename=ename,eemail=eemail,ephone=ephone,event_type=event_type,event_date=event_date,number_of_guests=number_of_guests,budget=budget,message=message,status=status,enquiry_date=enquiry_date)

        enquiry.save()
        return redirect('/Enquiry/')

    today = date.today()
    today_str = today.isoformat()
    max_date = date(today.year + 2, 12, 31).isoformat()

    return render(request, 'admin/editEnquiry.html', {
        'enquiry': enquiry,
        'today_date': today_str,
        'max_date': max_date
    })



def engagementeventdata(request):
    enevent=engagementevent.objects.all()
    return render(request,'admin/engagementevent.html',{'enevent':enevent})

def addengagement(request):
    if request.method == 'POST':
        enname = request.POST['enname']
        enphone = request.POST['enphone']
        enguest = request.POST['enguest']
        enstatus = request.POST['enstatus']
        endate = request.POST['endate']
        enphoto = request.FILES.get('enphoto')
        enrequired = request.POST['enrequired']
        enamount = request.POST['enamount']
        encountry = request.POST['encountry']
        encity = request.POST['encity']
        enaddress = request.POST['enaddress']
        eneventname = request.POST['eneventname']
        enfamount = request.POST['enfamount']

        try:
            event_date = date.fromisoformat(endate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('/addengagement/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect('/addengagement/')

        # --- Discount validation logic ---
        try:
            enamount_int = int(enamount)
            enfamount_int = int(enfamount)
        except ValueError:
            messages.error(request, "Invalid numeric value for amount or final amount.")
            return redirect('/addengagement/')

        discount = enamount_int - enfamount_int
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000. Please enter a valid final amount.")
            return redirect('/addengagement/')

        # Save engagement if all validations pass
        engagement = engagementevent(
            enname=enname, enphone=enphone, enguest=enguest, enstatus=enstatus,
            endate=event_date, enphoto=enphoto, enrequired=enrequired,
            enamount=enamount_int, encountry=encountry, encity=encity,
            enaddress=enaddress, eneventname=eneventname, enfamount=enfamount_int
        )

        engagement.save()
        messages.success(request, "Engagement saved successfully.")
        return redirect('/engagementevent/')

    today = date.today()
    max_date = today + timedelta(days=2*365)
    return render(request, 'admin/addengagement.html', {
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })

from django.template.loader import get_template
from django.http import HttpResponse
from xhtml2pdf import pisa
from datetime import date
from django.shortcuts import get_object_or_404
from .models import engagementevent

def download_engagement_pdf(request, id):
    engagement = get_object_or_404(engagementevent, enid=id)

    # Build absolute image URL here
    photo_url = request.build_absolute_uri(engagement.enphoto.url) if engagement.enphoto else None

    template_path = 'admin/engagement_pdf_template.html'
    context = {
        'engagement': engagement,
        'today_date': date.today(),
        'photo_url': photo_url,
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="engagement_details.pdf"'

    template = get_template(template_path)
    html = template.render(context)
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: %s' % pisa_status.err)
    return response


def link_callback(uri, rel):
    """ For loading static/media files in PDF """
    if uri.startswith('/media/'):
        path = os.path.join(settings.MEDIA_ROOT, uri.replace('/media/', ''))
    elif uri.startswith('/static/'):
        path = os.path.join(settings.STATIC_ROOT, uri.replace('/static/', ''))
    else:
        return uri

    return path



def editengagementdata(request, id):
    engagement = engagementevent.objects.get(enid=id)

    if request.method == 'POST':
        engagement.enname = request.POST['enname']
        engagement.enphone = request.POST['enphone']
        engagement.enguest = request.POST['enguest']
        engagement.enstatus = request.POST['enstatus']
        endate = request.POST['endate']
        new_photo = request.FILES.get('enphoto')
        engagement.enrequired = request.POST['enrequired']
        enamount = request.POST['enamount']
        enfamount = request.POST['enfamount']
        engagement.encountry = request.POST['encountry']
        engagement.encity = request.POST['encity']
        engagement.enaddress = request.POST['enaddress']
        engagement.eneventname = request.POST['eneventname']

        # Date validation
        try:
            event_date = date.fromisoformat(endate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect(f'/editengagement/{id}')

        today = date.today()
        max_allowed = today + timedelta(days=2 * 365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect(f'/editengagement/{id}')
        engagement.endate = event_date

        # Amount validation
        try:
            enamount_int = int(enamount)
            enfamount_int = int(enfamount)
        except ValueError:
            messages.error(request, "Invalid numeric value for amount or final amount.")
            return redirect(f'/editengagement/{id}')

        discount = enamount_int - enfamount_int
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000. Please enter a valid final amount.")
            return redirect(f'/editengagement/{id}')

        engagement.enamount = enamount_int
        engagement.enfamount = enfamount_int

        # Update photo if new one is uploaded
        if new_photo:
            engagement.enphoto = new_photo

        engagement.save()
        messages.success(request, "Engagement updated successfully.")
        return redirect('/engagementevent/')

    today = date.today()
    max_date = today + timedelta(days=2 * 365)

    return render(request, 'admin/editengagement.html', {
        'engagement': engagement,
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat()
    })


def mehndievent(request):
    mehndieventdata=Mehndievents.objects.all()
    return render(request,'admin/mehndievent.html',{'mehndievent':mehndieventdata})

def addmehndi(request):
    if request.method == 'POST':
        mname = request.POST['mname']
        mphone = request.POST['mphone']
        mguest = request.POST['mguest']
        mstatus = request.POST['mstatus']
        mdate = request.POST['mdate']
        mphoto = request.FILES.get('mphoto')
        mrequired = request.POST['mrequired']
        mamount = int(request.POST['mamount'])
        mfamount = int(request.POST['mfamount'])
        mcity = request.POST['mcity']
        mcountry = request.POST['mcountry']
        maddress = request.POST['maddress']
        meventname = request.POST['meventname']

        # Date validation
        try:
            event_date = date.fromisoformat(mdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('/addmehndi/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect('/addmehndi/')

        # ✅ Discount validation (max ₹10,000)
        discount = mamount - mfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect('/addmehndi/')

        # Save the data
        mehndi = Mehndievents(
            mname=mname,
            mphone=mphone,
            mguest=mguest,
            mstatus=mstatus,
            mdate=event_date,
            mphoto=mphoto,
            mrequired=mrequired,
            mamount=mamount,
            mfamount=mfamount,
            mcity=mcity,
            mcountry=mcountry,
            maddress=maddress,
            meventname=meventname
        )
        mehndi.save()
        messages.success(request, "Mehndi saved successfully.")
        return redirect('/mehndievent/')  # make sure this URL/view is correct

    today = date.today()
    max_date = today + timedelta(days=2*365)
    return render(request, 'admin/addmehndi.html', {
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })

def download_mehndi_pdf(request, id):
    mehndi = get_object_or_404(Mehndievents, mid=id)

    # Generate full photo path (if exists)
    photo_url = request.build_absolute_uri(mehndi.mphoto.url) if mehndi.mphoto else None

    template_path = 'admin/mehndi_pdf_template.html'
    context = {
        'mehndi': mehndi,
        'photo_url': photo_url,
        'today_date': date.today()
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="mehndi_event_details.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: %s' % pisa_status.err)

    return response

def updatemehndidata(request, id):
    mehndi = Mehndievents.objects.get(mid=id)

    if request.method == 'POST':
        mname = request.POST['mname']
        mphone = request.POST['mphone']
        mguest = request.POST['mguest']
        mstatus = request.POST['mstatus']
        mdate = request.POST['mdate']
        mphoto = request.FILES.get('mphoto')  # Optional update
        mrequired = request.POST['mrequired']
        mamount = int(request.POST['mamount'])
        mfamount = int(request.POST['mfamount'])
        mcity = request.POST['mcity']
        mcountry = request.POST['mcountry']
        maddress = request.POST['maddress']
        meventname = request.POST['meventname']

        try:
            event_date = date.fromisoformat(mdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect(f'/updatemehndi/{id}/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect(f'/updatemehndi/{id}/')

        discount = mamount - mfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect(f'/updatemehndi/{id}/')

        # Update fields
        mehndi.mname = mname
        mehndi.mphone = mphone
        mehndi.mguest = mguest
        mehndi.mstatus = mstatus
        mehndi.mdate = event_date
        if mphoto:  # Only update if new photo is uploaded
            mehndi.mphoto = mphoto
        mehndi.mrequired = mrequired
        mehndi.mamount = mamount
        mehndi.mfamount = mfamount
        mehndi.mcity = mcity
        mehndi.mcountry = mcountry
        mehndi.maddress = maddress
        mehndi.meventname = meventname

        mehndi.save()
        messages.success(request, "Mehndi event updated successfully.")
        return redirect('/mehndievent/')

    today = date.today()
    max_date = today + timedelta(days=2*365)

    return render(request, 'admin/updatemehndi.html', {
        'mehndi': mehndi,
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })

def haldievent(request):
    haldidata=Haldievents.objects.all()
    return render(request,'admin/haldievent.html',{'haldidata':haldidata})

def addhaldi(request):
     if (request.method == 'POST'):
        hname = request.POST['hname']
        hphone = request.POST['hphone']
        hguest = request.POST['hguest']
        hstatus = request.POST['hstatus']
        hdate = request.POST['hdate']
        hphoto = request.FILES.get('hphoto')
        hrequired = request.POST['hrequired']
        hamount = int(request.POST['hamount'])
        hfamount = int(request.POST['hfamount'])
        hcity = request.POST['hcity']
        hcountry = request.POST['hcountry']
        haddress = request.POST['haddress']
        heventname = request.POST['heventname']

        # Date validation
        try:
            event_date = date.fromisoformat(hdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('/addmehndi/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect('/addmehndi/')

        # ✅ Discount validation (max ₹10,000)
        discount = hamount - hfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect('/addmehndi/')

        # Save the data
        mehndi = Haldievents(
            hname=hname,
            hphone=hphone,
            hguest=hguest,
            hstatus=hstatus,
            hdate=event_date,
            hphoto=hphoto,
            hrequired=hrequired,
            hamount=hamount,
            hfamount=hfamount,
            hcity=hcity,
            hcountry=hcountry,
            haddress=haddress,
            heventname=heventname
        )

        mehndi.save()
        messages.success(request, "Haldi saved successfully.")
        return redirect('/haldievent/')  
     
     today=date.today()
     max_date = today + timedelta(days=2*365)
     return render(request, 'admin/addhaldi.html', {
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
     })
    
def updatehaldidata(request, id):
    haldi_event = Haldievents.objects.get(hid=id)

    if request.method == 'POST':
        hname = request.POST['hname']
        hphone = request.POST['hphone']
        hguest = request.POST['hguest']
        hstatus = request.POST['hstatus']
        hdate = request.POST['hdate']
        hphoto = request.FILES.get('hphoto')  # optional
        hrequired = request.POST['hrequired']
        hamount = int(request.POST['hamount'])
        hfamount = int(request.POST['hfamount'])
        hcity = request.POST['hcity']
        hcountry = request.POST['hcountry']
        haddress = request.POST['haddress']
        heventname = request.POST['heventname']

        # Validate date
        try:
            event_date = date.fromisoformat(hdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect(f'/updatehaldi/{id}/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect(f'/updatehaldi/{id}/')

        # Validate discount
        discount = hamount - hfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect(f'/updatehaldi/{id}/')

        # Update fields
        haldi_event.hname = hname
        haldi_event.hphone = hphone
        haldi_event.hguest = hguest
        haldi_event.hstatus = hstatus
        haldi_event.hdate = event_date
        if hphoto:
            haldi_event.hphoto = hphoto  # only update if new image provided
        haldi_event.hrequired = hrequired
        haldi_event.hamount = hamount
        haldi_event.hfamount = hfamount
        haldi_event.hcity = hcity
        haldi_event.hcountry = hcountry
        haldi_event.haddress = haddress
        haldi_event.heventname = heventname

        haldi_event.save()
        messages.success(request, "Haldi event updated successfully.")
        return redirect('/haldievent/')

    # Render update form with initial data
    today = date.today()
    max_date = today + timedelta(days=2*365)
    return render(request, 'admin/updatehaldis.html', {
        'haldi': haldi_event,
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })

def download_haldi_pdf(request, id):
    haldi = get_object_or_404(Haldievents, hid=id)

    # Generate full photo path (if exists)
    photo_url = request.build_absolute_uri(haldi.hphoto.url) if haldi.hphoto else None

    template_path = 'admin/haldi_pdf_template.html'
    context = {
        'haldi': haldi,
        'photo_url': photo_url,
        'today_date': date.today()
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="haldi_event_details.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: %s' % pisa_status.err)

    return response



def marriage(request):
    marriagedata=Marriageevent.objects.all()
    return render(request,'admin/marriage.html',{'marriagedata':marriagedata})

def addmarriage(request):
    if(request.method == 'POST'):
        mname = request.POST['mname']
        mphone = request.POST['mphone']
        mguest = request.POST['mguest']
        mstatus = request.POST['mstatus']
        mdate = request.POST['mdate']
        mphoto = request.FILES.get('mphoto')
        mrequired = request.POST['mrequired']
        mamount = int(request.POST['mamount'])
        mfamount = int(request.POST['mfamount'])
        mcity = request.POST['mcity']
        mcountry = request.POST['mcountry']
        maddress = request.POST['maddress']
        meventname = request.POST['meventname']

        # Date validation
        try:
            event_date = date.fromisoformat(mdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('/addmehndi/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect('/addmehndi/')

        # ✅ Discount validation (max ₹10,000)
        discount = mamount - mfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect('/addmehndi/')

        # Save the data
        marraige = Marriageevent(
            mname=mname,
            mphone=mphone,
            mguest=mguest,
            mstatus=mstatus,
            mdate=event_date,
            mphoto=mphoto,
            mrequired=mrequired,
            mamount=mamount,
            mfamount=mfamount,
            mcity=mcity,
            mcountry=mcountry,
            maddress=maddress,
            meventname=meventname
        )

        marraige.save()
        messages.success(request, "Marriage saved successfully.")
        return redirect('/marriage/')  
     
    today=date.today()
    max_date = today + timedelta(days=2*365)
    return render(request, 'admin/addmarriage.html', {
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
     })

def updatemarriagedata(request, id):
    marriage = Marriageevent.objects.get(mid=id)

    if request.method == 'POST':
        marriage.mname = request.POST['mname']
        marriage.mphone = request.POST['mphone']
        marriage.mguest = request.POST['mguest']
        marriage.mstatus = request.POST['mstatus']
        marriage.mdate = request.POST['mdate']
        marriage.mrequired = request.POST['mrequired']
        marriage.mamount = int(request.POST['mamount'])
        marriage.mfamount = int(request.POST['mfamount'])
        marriage.mcity = request.POST['mcity']
        marriage.mcountry = request.POST['mcountry']
        marriage.maddress = request.POST['maddress']
        marriage.meventname = request.POST['meventname']

        if 'mphoto' in request.FILES:
            marriage.mphoto = request.FILES['mphoto']

        # Validate date
        try:
            event_date = date.fromisoformat(marriage.mdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect(f'/updatemarriage/{id}/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)
        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect(f'/updatemarriage/{id}/')

        # Validate discount
        discount = marriage.mamount - marriage.mfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect(f'/updatemarriage/{id}/')

        marriage.save()
        messages.success(request, "Marriage event updated successfully.")
        return redirect('/marriage/')

    today = date.today()
    max_date = today + timedelta(days=2*365)

    return render(request, 'admin/updatemarriages.html', {
        'marriage': marriage,
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })

def download_marriage_pdf(request, id):
    marriage = get_object_or_404(Marriageevent, mid=id)

    # Generate full photo URL (if photo exists)
    photo_url = request.build_absolute_uri(marriage.mphoto.url) if marriage.mphoto else None

    template_path = 'admin/marriage_pdf_template.html'
    context = {
        'marriage': marriage,
        'photo_url': photo_url,
        'today_date': date.today()
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="marriage_event_details.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: %s' % pisa_status.err)

    return response


def Reception(request):
    receptiondata=Receiptionevent.objects.all()
    return render(request,'admin/Reception.html',{'receptiondata':receptiondata})

def addReception(request):
    if(request.method == 'POST'):
        rname = request.POST['rname']
        rphone = request.POST['rphone']
        rguest = request.POST['rguest']
        rstatus = request.POST['rstatus']
        rdate = request.POST['rdate']
        rphoto = request.FILES.get('rphoto')
        rrequired = request.POST['rrequired']
        ramount = int(request.POST['ramount'])
        rfamount = int(request.POST['rfamount'])
        rcity = request.POST['rcity']
        rcountry = request.POST['rcountry']
        raddress = request.POST['raddress']
        reventname = request.POST['reventname']

        # Date validation
        try:
            event_date = date.fromisoformat(rdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('/addmehndi/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect('/addmehndi/')

        # ✅ Discount validation (max ₹10,000)
        discount = ramount - rfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect('/addmehndi/')

        # Save the data
        Reception = Receiptionevent(
            rname=rname,
            rphone=rphone,
            rguest=rguest,
            rstatus=rstatus,
            rdate=event_date,
            rphoto=rphoto,
            rrequired=rrequired,
            ramount=ramount,
            rfamount=rfamount,
            rcity=rcity,
            rcountry=rcountry,
            raddress=raddress,
            reventname=reventname
        )

        Reception.save()
        messages.success(request, "Reception event saved successfully.")
        return redirect('/Reception/')  
     
    today=date.today()
    max_date = today + timedelta(days=2*365)
    return render(request, 'admin/addReception.html', {
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
     })


def updatereceptiondata(request, id):
    reception = Receiptionevent.objects.get(rid=id)

    if request.method == 'POST':
        reception.rname = request.POST['rname']
        reception.rphone = request.POST['rphone']
        reception.rguest = request.POST['rguest']
        reception.rstatus = request.POST['rstatus']
        reception.rdate = request.POST['rdate']
        reception.rrequired = request.POST['rrequired']
        reception.ramount = int(request.POST['ramount'])
        reception.rfamount = int(request.POST['rfamount'])
        reception.rcity = request.POST['rcity']
        reception.rcountry = request.POST['rcountry']
        reception.raddress = request.POST['raddress']
        reception.reventname = request.POST['reventname']

        if 'rphoto' in request.FILES:
            reception.rphoto = request.FILES['rphoto']

        # Validate date
        try:
            event_date = date.fromisoformat(reception.rdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect(f'/updatereception/{id}/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)
        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect(f'/updatereception/{id}/')

        # Validate discount
        discount = reception.ramount - reception.rfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect(f'/updatereception/{id}/')

        reception.save()
        messages.success(request, "Reception event updated successfully.")
        return redirect('/Reception/')

    today = date.today()
    max_date = today + timedelta(days=2*365)

    return render(request, 'admin/updatereception.html', {
        'reception': reception,
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })


def download_reception_pdf(request, id):
    reception = get_object_or_404(Receiptionevent, rid=id)

    photo_url = request.build_absolute_uri(reception.rphoto.url) if reception.rphoto else None

    template_path = 'admin/reception_pdf_template.html'
    context = {
        'reception': reception,
        'photo_url': photo_url,
        'today_date': date.today()
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="reception_event_details.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: %s' % pisa_status.err)

    return response
   
def anniversaryevent(request):
    anniversarydata=Anniversaryevent.objects.all()
    return render(request,'admin/anniversaryevent.html',{'anniversarydata':anniversarydata})

def addanniversaryevent(request):
    if(request.method == 'POST'):
        aname = request.POST['aname']
        aphone = request.POST['aphone']
        aguest = request.POST['aguest']
        astatus = request.POST['astatus']
        adate = request.POST['adate']
        aphoto = request.FILES.get('aphoto')
        arequired = request.POST['arequired']
        aamount = int(request.POST['aamount'])
        afamount = int(request.POST['afamount'])
        acity = request.POST['acity']
        acountry = request.POST['acountry']
        aaddress = request.POST['aaddress']
        aeventname = request.POST['aeventname']

        # Date validation
        try:
            event_date = date.fromisoformat(adate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('/addanniversaryevent/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect('/addmehndi/')

        # ✅ Discount validation (max ₹10,000)
        discount = aamount - afamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect('/addmehndi/')

        # Save the data
        anniversary = Anniversaryevent(
            aname=aname,
            aphone=aphone,
            aguest=aguest,
            astatus=astatus,
            adate=event_date,
            aphoto=aphoto,
            arequired=arequired,
            aamount=aamount,
            afamount=afamount,
            acity=acity,
            acountry=acountry,
            aaddress=aaddress,
            aeventname=aeventname
        )

        anniversary.save()
        messages.success(request, "Anniversary event saved successfully.")
        return redirect('/anniversaryevent/')  
     
    today=date.today()
    max_date = today + timedelta(days=2*365)
    return render(request, 'admin/addanniversaryevent.html', {
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
     })


def updateanniversarydata(request, id):
    anniversary = Anniversaryevent.objects.get(aid=id)

    if request.method == 'POST':
        anniversary.aname = request.POST['aname']
        anniversary.aphone = request.POST['aphone']
        anniversary.aguest = request.POST['aguest']
        anniversary.astatus = request.POST['astatus']
        anniversary.adate = request.POST['adate']
        anniversary.arequired = request.POST['arequired']
        anniversary.aamount = int(request.POST['aamount'])
        anniversary.afamount = int(request.POST['afamount'])
        anniversary.acity = request.POST['acity']
        anniversary.acountry = request.POST['acountry']
        anniversary.aaddress = request.POST['aaddress']
        anniversary.aeventname = request.POST['aeventname']

        if 'aphoto' in request.FILES:
            anniversary.aphoto = request.FILES['aphoto']

        # Validate date
        try:
            event_date = date.fromisoformat(anniversary.adate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect(f'/updateanniversary/{id}/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)
        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect(f'/updateanniversary/{id}/')

        # Validate discount
        discount = anniversary.aamount - anniversary.afamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect(f'/updateanniversary/{id}/')

        anniversary.save()
        messages.success(request, "Anniversary event updated successfully.")
        return redirect('/anniversaryevent/')

    today = date.today()
    max_date = today + timedelta(days=2*365)

    return render(request, 'admin/updateanniversary.html', {
        'anniversary': anniversary,
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })


def download_anniversary_pdf(request, id):
    anniversary = get_object_or_404(Anniversaryevent, aid=id)

    photo_url = request.build_absolute_uri(anniversary.aphoto.url) if anniversary.aphoto else None

    template_path = 'admin/anniversary_pdf_template.html'
    context = {
        'anniversary': anniversary,
        'photo_url': photo_url,
        'today_date': date.today()
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="anniversary_event_details.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: %s' % pisa_status.err)

    return response

def birthdayevent(request):
    birthday=Birthdays.objects.all()
    return render(request,'admin/birthdayevent.html',{'birthday':birthday})

def addbirthdayevent(request):
     if (request.method == 'POST'):
        bname = request.POST['bname']
        bphone = request.POST['bphone']
        bguest = request.POST['bguest']
        bstatus = request.POST['bstatus']
        bdate = request.POST['bdate']
        bphoto = request.FILES.get('bphoto')
        brequired = request.POST['brequired']
        bamount = int(request.POST['bamount'])
        bfamount = int(request.POST['bfamount'])
        bcity = request.POST['bcity']
        bcountry = request.POST['bcountry']
        baddress = request.POST['baddress']
        beventname = request.POST['beventname']

            # Date validation
        try:
            event_date = date.fromisoformat(bdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('/addbirthdayevent/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect('/addbirthdayevent/')

        # ✅ Discount validation (max ₹10,000)
        discount = bamount - bfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect('/addbirthdayevent/')

        # Save the data
        birthday = Birthdays(
          bname=bname,
          bphone=bphone,
          bguest=bguest,
          bstatus=bstatus,
          bdate=event_date,
          bphoto=bphoto,
          brequired=brequired,
          bamount=bamount,
          bfamount=bfamount,
          bcity=bcity,
          bcountry=bcountry,
          baddress=baddress,
          beventname=beventname
        )

        birthday.save()
        messages.success(request, "Birthday saved successfully.")
        return redirect('/birthdayevent/')  
     
     today=date.today()
     max_date = today + timedelta(days=2*365)
     return render(request, 'admin/addbirthdayevent.html', {
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
     })


def updatebirthdaydata(request, id):
    birthday = Birthdays.objects.get(bid=id)

    if request.method == 'POST':
        birthday.bname = request.POST['bname']
        birthday.bphone = request.POST['bphone']
        birthday.bguest = request.POST['bguest']
        birthday.bstatus = request.POST['bstatus']
        birthday.bdate = request.POST['bdate']
        birthday.brequired = request.POST['brequired']
        birthday.bamount = int(request.POST['bamount'])
        birthday.bfamount = int(request.POST['bfamount'])
        birthday.bcity = request.POST['bcity']
        birthday.bcountry = request.POST['bcountry']
        birthday.baddress = request.POST['baddress']
        birthday.beventname = request.POST['beventname']

        if 'bphoto' in request.FILES:
            birthday.bphoto = request.FILES['bphoto']

        # Validate date
        try:
            event_date = date.fromisoformat(birthday.bdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect(f'/updatebirthday/{id}/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)
        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect(f'/updatebirthday/{id}/')

        # Validate discount
        discount = birthday.bamount - birthday.bfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect(f'/updatebirthday/{id}/')

        birthday.save()
        messages.success(request, "Birthday event updated successfully.")
        return redirect('/birthdayevent/')

    today = date.today()
    max_date = today + timedelta(days=2*365)

    return render(request, 'admin/updatebirthday.html', {
        'birthday': birthday,
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })


def download_birthday_pdf(request, id):
    birthday = get_object_or_404(Birthdays, bid=id)

    photo_url = request.build_absolute_uri(birthday.bphoto.url) if birthday.bphoto else None

    template_path = 'admin/birthday_pdf_template.html'
    context = {
        'birthday': birthday,
        'photo_url': photo_url,
        'today_date': date.today()
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="birthday_event_details.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: %s' % pisa_status.err)

    return response



def nameceremony(request):
    namecaremoneyy=Nameceremonys.objects.all()
    return render(request,'admin/nameceremony.html',{'namecaremoneyy':namecaremoneyy})

def addnameceremony(request):
     if (request.method == 'POST'):
        nname = request.POST['nname']
        nphone = request.POST['nphone']
        nguest = request.POST['nguest']
        nstatus = request.POST['nstatus']
        ndate = request.POST['ndate']
        nphoto = request.FILES.get('nphoto')
        nrequired = request.POST['nrequired']
        namount = int(request.POST['namount'])
        nfamount = int(request.POST['nfamount'])
        ncity = request.POST['ncity']
        ncountry = request.POST['ncountry']
        naddress = request.POST['naddress']
        neventname = request.POST['neventname']

            # Date validation
        try:
            event_date = date.fromisoformat(ndate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('/addnameceremony/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect('/addnameceremony/')

        # ✅ Discount validation (max ₹10,000)
        discount = namount - nfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect('/addnameceremony/')

        # Save the data
        namecaremony = Nameceremonys(
         nname=nname,
         nphone=nphone,
         nguest=nguest,
         nstatus=nstatus,
         ndate=event_date,
         nphoto=nphoto,
         nrequired=nrequired,
         namount=namount,
         nfamount=nfamount,
         ncity=ncity,
         ncountry=ncountry,
         naddress=naddress,
         neventname=neventname
        )

        namecaremony.save()
        messages.success(request, "Name Ceremony saved successfully.")
        return redirect('/nameceremony/')  
     
     today=date.today()
     max_date = today + timedelta(days=2*365)
     return render(request, 'admin/addnameceremony.html', {
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
     })
    
def updatenameceremonydata(request, id):
    nameceremony = Nameceremonys.objects.get(nid=id)

    if request.method == 'POST':
        nameceremony.nname = request.POST['nname']
        nameceremony.nphone = request.POST['nphone']
        nameceremony.nguest = request.POST['nguest']
        nameceremony.nstatus = request.POST['nstatus']
        nameceremony.ndate = request.POST['ndate']
        nameceremony.nrequired = request.POST['nrequired']
        nameceremony.namount = int(request.POST['namount'])
        nameceremony.nfamount = int(request.POST['nfamount'])
        nameceremony.ncity = request.POST['ncity']
        nameceremony.ncountry = request.POST['ncountry']
        nameceremony.naddress = request.POST['naddress']
        nameceremony.neventname = request.POST['neventname']

        if 'nphoto' in request.FILES:
            nameceremony.nphoto = request.FILES['nphoto']

        # Validate date
        try:
            event_date = date.fromisoformat(nameceremony.ndate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect(f'/updatenameceremony/{id}/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)
        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect(f'/updatenameceremony/{id}/')

        # Validate discount
        discount = nameceremony.namount - nameceremony.nfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect(f'/updatenameceremony/{id}/')

        nameceremony.save()
        messages.success(request, "Name Ceremony event updated successfully.")
        return redirect('/nameceremony/')

    today = date.today()
    max_date = today + timedelta(days=2*365)

    return render(request, 'admin/updatenameceremony.html', {
        'nameceremony': nameceremony,
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })


def download_nameceremony_pdf(request, id):
    nameceremony = get_object_or_404(Nameceremonys, nid=id)

    photo_url = request.build_absolute_uri(nameceremony.nphoto.url) if nameceremony.nphoto else None

    template_path = 'admin/nameceremony_pdf_template.html'
    context = {
        'nameceremony': nameceremony,
        'photo_url': photo_url,
        'today_date': date.today()
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="name_ceremony_event_details.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: %s' % pisa_status.err)

    return response

def babyshower(request):
    babyshowerr=Babyshowers.objects.all()
    return render(request,'admin/babyshower.html',{'babyshowerr':babyshowerr})

def addbabyshower(request):
    if (request.method == 'POST'):
        bname = request.POST['bname']
        bphone = request.POST['bphone']
        bguest = request.POST['bguest']
        bstatus = request.POST['bstatus']
        bdate = request.POST['bdate']
        bphoto = request.FILES.get('bphoto')
        brequired = request.POST['brequired']
        bamount = int(request.POST['bamount'])
        bfamount = int(request.POST['bfamount'])
        bcity = request.POST['bcity']
        bcountry = request.POST['bcountry']
        baddress = request.POST['baddress']
        beventname = request.POST['beventname']

            # Date validation
        try:
            event_date = date.fromisoformat(bdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('/addbabyshower')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)

        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect('/addbabyshower/')

        # ✅ Discount validation (max ₹10,000)
        discount = bamount - bfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect('/addbabyshower/')

        # Save the data
        babyshower = Babyshowers(
          bname=bname,
          bphone=bphone,
          bguest=bguest,
          bstatus=bstatus,
          bdate=event_date,
          bphoto=bphoto,
          brequired=brequired,
          bamount=bamount,
          bfamount=bfamount,
          bcity=bcity,
          bcountry=bcountry,
          baddress=baddress,
          beventname=beventname
        )

        babyshower.save()
        messages.success(request, "baby shower saved successfully.")
        return redirect('/babyshower/')  
     
    today=date.today()
    max_date = today + timedelta(days=2*365)
    return render(request, 'admin/addbabyshower.html', {
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
     })

def updatebabyshowerdata(request, id):
    babyshower = Babyshowers.objects.get(bid=id)

    if request.method == 'POST':
        babyshower.bname = request.POST['bname']
        babyshower.bphone = request.POST['bphone']
        babyshower.bguest = request.POST['bguest']
        babyshower.bstatus = request.POST['bstatus']
        babyshower.bdate = request.POST['bdate']
        babyshower.brequired = request.POST['brequired']
        babyshower.bamount = int(request.POST['bamount'])
        babyshower.bfamount = int(request.POST['bfamount'])
        babyshower.bcity = request.POST['bcity']
        babyshower.bcountry = request.POST['bcountry']
        babyshower.baddress = request.POST['baddress']
        babyshower.beventname = request.POST['beventname']

        if 'bphoto' in request.FILES:
            babyshower.bphoto = request.FILES['bphoto']

        # Validate date
        try:
            event_date = date.fromisoformat(babyshower.bdate)
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect(f'/updatebabyshower/{id}/')

        today = date.today()
        max_allowed = today + timedelta(days=2*365)
        if not (today <= event_date <= max_allowed):
            messages.error(request, "Please select a valid date (today or within next 2 years).")
            return redirect(f'/updatebabyshower/{id}/')

        # Validate discount
        discount = babyshower.bamount - babyshower.bfamount
        if discount > 10000:
            messages.error(request, "Discount cannot exceed ₹10,000.")
            return redirect(f'/updatebabyshower/{id}/')

        babyshower.save()
        messages.success(request, "Baby Shower event updated successfully.")
        return redirect('/babyshower/')

    today = date.today()
    max_date = today + timedelta(days=2*365)

    return render(request, 'admin/updatebabyshower.html', {
        'babyshower': babyshower,
        'today_date': today.isoformat(),
        'max_date': max_date.isoformat(),
    })


def download_babyshower_pdf(request, id):
    babyshower = get_object_or_404(Babyshowers, bid=id)

    photo_url = request.build_absolute_uri(babyshower.bphoto.url) if babyshower.bphoto else None

    template_path = 'admin/babyshower_pdf_template.html'
    context = {
        'babyshower': babyshower,
        'photo_url': photo_url,
        'today_date': date.today()
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="baby_shower_event_details.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF: %s' % pisa_status.err)

    return response

def sidebar_notification(request):
    today = date.today()
    ten_days = today + timedelta(days=10)

    haldi = Haldievents.objects.filter(hdate__range=(today, ten_days)).values('hname', 'hdate')
    mehndi = Mehndievents.objects.filter(mdate__range=(today, ten_days)).values('mname', 'mdate')
    engagement = engagementevent.objects.filter(endate__range=(today, ten_days)).values('enname', 'endate')
    marriage = Marriageevent.objects.filter(mdate__range=(today, ten_days)).values('mname', 'mdate')
    reception = Receiptionevent.objects.filter(rdate__range=(today, ten_days)).values('rname', 'rdate')
    anniversary = Anniversaryevent.objects.filter(adate__range=(today, ten_days)).values('aname', 'adate')
    birthday = Birthdays.objects.filter(bdate__range=(today, ten_days)).values('bname', 'bdate')
    namecaremony = Nameceremonys.objects.filter(ndate__range=(today, ten_days)).values('nname', 'ndate')
    babyshower = Babyshowers.objects.filter(bdate__range=(today, ten_days)).values('bname', 'bdate')

    all_events = []

    for e in haldi:
        all_events.append({'name': e['hname'], 'date': e['hdate'], 'type': 'Haldi'})
    for e in mehndi:
        all_events.append({'name': e['mname'], 'date': e['mdate'], 'type': 'Mehndi'})
    for e in engagement:
        all_events.append({'name': e['enname'], 'date': e['endate'], 'type': 'Engagement'})
    for e in marriage:
        all_events.append({'name': e['mname'], 'date': e['mdate'], 'type': 'Marriage'})
    for e in reception:
        all_events.append({'name': e['rname'], 'date': e['rdate'], 'type': 'Reception'})
    
    for e in anniversary:
        all_events.append({'name': e['aname'], 'date': e['adate'], 'type': 'Anniversary'})
    
    for e in birthday:
        all_events.append({'name': e['bname'], 'date': e['bdate'], 'type': 'Birthdays'})
    
    for e in namecaremony:
        all_events.append({'name': e['nname'], 'date': e['ndate'], 'type': 'Nameceremonys'})
    
    for e in babyshower:
        all_events.append({'name': e['bname'], 'date': e['bdate'], 'type': 'Babyshower'})
    
    sorted_events = sorted(all_events, key=lambda x: x['date'])

    return render(request, 'admin/sidebar_notification.html', {'events': sorted_events})

from django.http import JsonResponse

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import messages
from .models import (
    Payment, engagementevent, Mehndievents, Haldievents, Marriageevent
)
from django.db.models import Sum

def create_payment(request):
    if request.method == 'POST':
        name = request.POST['name']
        event_type = request.POST['event_type']
        event_name = request.POST['event_name']
        famount = int(request.POST['famount'])
        received = int(request.POST['received_amount'])

        total_prev = Payment.objects.filter(name=name).aggregate(Sum('received_amount'))['received_amount__sum'] or 0
        total_received = total_prev + received
        pending = famount - total_received

        if total_received > famount:
            messages.error(request, f"❌ You already paid ₹{total_prev}. Payment exceeds limit.")
            return redirect('create_payment')

        Payment.objects.create(
            name=name,
            event_type=event_type,
            event_name=event_name,
            famount=famount,
            received_amount=received,
            pending_amount=pending
        )

        if pending == 0:
            messages.success(request, f"✅ Full payment complete: ₹{famount}")
        else:
            messages.success(request, f"✅ ₹{received} received. ₹{pending} still pending.")

        return redirect('create_payment')

    # Get all names across all events
    all_names = []

    for event in engagementevent.objects.all():
        all_names.append({'name': event.enname, 'type': 'Engagement'})
    for event in Mehndievents.objects.all():
        all_names.append({'name': event.mname, 'type': 'Mehndi'})
    for event in Haldievents.objects.all():
        all_names.append({'name': event.hname, 'type': 'Haldi'})
    for event in Marriageevent.objects.all():
        all_names.append({'name': event.mname, 'type': 'Marriage'})
    for event in Receiptionevent.objects.all():
        all_names.append({'name': event.rname, 'type': 'Reception'})
    for event in Anniversaryevent.objects.all():
        all_names.append({'name': event.aname, 'type': 'Anniversary'})
    for event in Birthdays.objects.all():
        all_names.append({'name': event.bname, 'type': 'Birthdays'})
    for event in Nameceremonys.objects.all():
        all_names.append({'name': event.nname, 'type': 'Nameceremonys'})
    for event in Babyshowers.objects.all():
        all_names.append({'name': event.bname, 'type': 'Babyshower'})

    return render(request, 'admin/payment_form.html', {'all_names': all_names})

def get_event_info(request):
    name = request.GET.get('name')
    try:
        event = engagementevent.objects.get(enname=name)
        return JsonResponse({
            'event_type': 'Engagement',
            'event_name': event.eneventname,
            'famount': event.enfamount
        })
    except engagementevent.DoesNotExist:
        pass

    try:
        event = Mehndievents.objects.get(mname=name)
        return JsonResponse({
            'event_type': 'Mehndi',
            'event_name': event.meventname,
            'famount': event.mfamount
        })
    except Mehndievents.DoesNotExist:
        pass

    try:
        event = Haldievents.objects.get(hname=name)
        return JsonResponse({
            'event_type': 'Haldi',
            'event_name': event.heventname,
            'famount': event.hfamount
        })
    except Haldievents.DoesNotExist:
        pass

    try:
        event = Marriageevent.objects.get(mname=name)
        return JsonResponse({
            'event_type': 'Marriage',
            'event_name': event.meventname,
            'famount': event.mfamount
        })
    except Marriageevent.DoesNotExist:
        pass
    try:
        event = Receiptionevent.objects.get(rname=name)
        return JsonResponse({
            'event_type': 'Reception',
            'event_name': event.reventname,
            'famount': event.rfamount
        })
    except Receiptionevent.DoesNotExist:
        pass
    try:
        event = Nameceremonys.objects.get(nname=name)
        return JsonResponse({
            'event_type': 'Nameceremony',
            'event_name': event.neventname,
            'famount': event.nfamount
        })
    except Nameceremonys.DoesNotExist:
        pass
    try:
        event = Babyshowers.objects.get(bname=name)
        return JsonResponse({
            'event_type': 'Babyshower',
            'event_name': event.beventname,
            'famount': event.bfamount
        })
    except Babyshowers.DoesNotExist:
        pass

    return JsonResponse({'error': 'No event found'}, status=404)
