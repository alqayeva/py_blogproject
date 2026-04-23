from django.urls import path
from . import views
app_name='user'
urlpatterns=[
   path('register_view/',views.register_view,name='register_view'),
   path('login_view/',views.login_view,name='login_view'),
   path('logout/',views.logout_view,name='logout'),
]