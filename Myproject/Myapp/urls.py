from django.contrib import admin
from django.urls import path,include
from django.conf.urls.static import static
from .views import *

urlpatterns = [
    path('',base,name='base'),
    path('eventgallery/',eventgallery,name='eventgallery'),
    
    path('contact/',contact,name='contact'),
    path('displaycontact/',displaycontact,name='displaycontact'),
    
    path('about/',about,name='about'),
    path('marriageevent/',marriageevent,name='marriageevent'),
    path('anniversary/',anniversary ,name='anniversary'),
    path('birthdayparty/',birthdayparty ,name='birthdayparty'),
    path('namecaremony/',namecaremony ,name='namecaremony'),

    #admin
    
    path('login/',custom_login,name='login'),
    path('logout/',logout_view,name='logout'),
    path('adminside/',adminside,name='adminside'),
    path('usermanagement/',adminuser,name='usermanagement'),
    path('Enquiry/',adminenquiry,name='Enquiry'),
    path('adduser/',adduser,name='adduser'),
    path('edituser/<int:id>',updateuser,name='edituser'),
    path('deleteuser/<int:id>',deleteuser,name='deleteuser'),

    path('changeprofile/',change_profile,name='changeprofile'),
    path('addEnquiry/',addEnquiry,name='addEnquiry'),
    path('editEnquiry/<int:id>',editenquirydata,name='editEnquiry'),

    path('engagementevent/',engagementeventdata,name='engagementevent'),
    path('addengagement/',addengagement,name='addengagement'),
    path('editengagement/<int:id>',editengagementdata,name='editengagement'),
    path('download_engagement_pdf/<int:id>/',download_engagement_pdf, name='download_engagement_pdf'),



    path('mehndievent/',mehndievent,name='mehndievent'),
    path('addmehndi/',addmehndi,name='addmehndi'),
    path('updatemehndis/<int:id>',updatemehndidata,name='updatemehndis'),
    path('download_mehndi_pdf/<int:id>/',download_mehndi_pdf, name='download_mehndi_pdf'),


    path('haldievent/',haldievent,name='haldievent'),
    path('addhaldi/',addhaldi,name='addhaldi'),
    path('updatehaldi/<int:id>',updatehaldidata,name='updatehaldi'),
    path('download_haldi_pdf/<int:id>/',download_haldi_pdf, name='download_haldi_pdf'),

    path('marriage/',marriage,name='marriage'),
    path('addmarriage/',addmarriage,name='addmarriage'),
    path('updatemarriage/<int:id>',updatemarriagedata,name='updatemarriage'),
    path('download-marriage/<int:id>',download_marriage_pdf, name='download_marriage_pdf'),


    path('Reception/',Reception,name='Reception'),
    path('addReception/',addReception,name='addReception'),
    path('updatereception/<int:id>', updatereceptiondata, name='updatereception'),
    path('download-reception/<int:id>', download_reception_pdf, name='download_reception_pdf'),


    path('anniversaryevent/',anniversaryevent,name='anniversaryevent'),
    path('addanniversaryevent/',addanniversaryevent,name='addanniversaryevent'),
    path('updateanniversary/<int:id>', updateanniversarydata, name='updateanniversary'),
    path('download-anniversary/<int:id>', download_anniversary_pdf, name='download_anniversary_pdf'),


    path('birthdayevent/',birthdayevent,name='birthdayevent'),
    path('addbirthdayevent/',addbirthdayevent,name='addbirthdayevent'),
    path('updatebirthday/<int:id>', updatebirthdaydata, name='updatebirthday'),
    path('download-birthday/<int:id>', download_birthday_pdf, name='download_birthday_pdf'),



    path('nameceremony/',nameceremony,name='nameceremony'),
    path('addnameceremony/',addnameceremony,name='addnameceremony'),
    path('updatenameceremony/<int:id>', updatenameceremonydata, name='updatenameceremony'),
    path('download-nameceremony/<int:id>', download_nameceremony_pdf, name='download_nameceremony_pdf'),


    path('babyshower/',babyshower,name='babyshower'),
    path('addbabyshower/',addbabyshower,name='addbabyshower'),
    path('updatebabyshower/<int:id>', updatebabyshowerdata, name='updatebabyshower'),
    path('download-babyshower/<int:id>', download_babyshower_pdf, name='download_babyshower_pdf'),

    path('sidebar_notification/',sidebar_notification,name='sidebar_notification'),  
    
    path('create_payment/', create_payment, name='create_payment'),
    path('get_event_info/', get_event_info, name='get_event_info'),

      
    path('marriageevent/details/', marriage_details, name='marriage_details'),


]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
