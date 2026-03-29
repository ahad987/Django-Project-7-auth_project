from django.urls import path
from auth_app.views import *

urlpatterns = [
    path('',register_page, name='register_page'),
    path('login/',login_page, name='login_page'),
    path('home/',home_page, name='home_page'),
    path('logout/',logout_page, name='logout_page'),
]
