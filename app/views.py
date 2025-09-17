from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib import auth

# Create your views here.
def index(request):
    return render(request, 'index.html')

def signin(request):
    return render(request, 'signin.html')
    
def signup(request):
    return render(request, 'signup.html')

def signuppage(request):
    if request.method == "POST":
        uname = request.POST['username']
        el = request.POST['email']
        pas = request.POST['password']
        cpas = request.POST['confirm_password']

        try:
            user = User.objects.get(username=uname)
            return render(request, 'signup.html')
        except:
            user = User.objects.create_user(username=uname, email=el, password=pas)
            user.save()
            return render(request, 'signin.html')
    else:
        return render(request, 'signup.html')
 


def signinpage(request):
    if request.method == "POST":
        uname = request.POST['username']
        pas = request.POST['password']
        user = auth.authenticate(username=uname, password=pas)

        if user is not None:
            auth.login(request, user)
            return render(request, 'home.html')
        else:
            return render(request, 'signin.html', {'error': 'Invalid username or password'})
    else:
        return render(request, 'signin.html')
def homepage(request):
    return render(request,'home.html')
def logout_view(request):
    auth.logout(request)
    return render(request, 'signin.html')

