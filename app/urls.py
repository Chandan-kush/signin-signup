from django.urls import path
from . import views

urlpatterns = [
    path('',views.index),
    path('signin',views.signin,name='signin'),
    path('signup',views.signup,name='signup'),
    path('signuppage',views.signuppage,name='signuppage'),
    path('signinpage',views.signinpage,name='signinpage'),
    path('homepage',views.homepage,name='homepage'),
   path('logout', views.logout_view, name='logout'),   
]