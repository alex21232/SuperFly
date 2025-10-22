from django.urls import path
from Superfly.views import Homevieew

urlpatterns = [
    path('', Homevieew.as_view(), name='home'),
]