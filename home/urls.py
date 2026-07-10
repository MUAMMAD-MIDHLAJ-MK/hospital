from django.urls import path

from home.views import home_view,about_view,help_view

app_name = 'home'
urlpatterns = [

path('', home_view, name='home'),

path('about/', about_view, name='about_view'),
path('help/', help_view, name='help_view'),
]