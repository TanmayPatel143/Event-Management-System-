from django.shortcuts import redirect

class AdminAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path

        # Protect only /adminside and related backend URLs
        protected_paths = ['/adminside/', '/usermanagement/','/Enquiry/','/adduser/','/addEnquiry/','/engagementevent/','/addengagement/','/mehndievent/','/addmehndi/','/haldievent/','/addhaldi/','/marriage/','/addmarriage/','/Reception/','/addReception/','/anniversaryevent/',
        '/addanniversaryevent/','/birthdayevent/','/addbirthdayevent/','/nameceremony/','/addnameceremony/','/addbabyshower/']

        if path in protected_paths and not request.session.get('uid'):
            return redirect('/login/')

        return self.get_response(request)
