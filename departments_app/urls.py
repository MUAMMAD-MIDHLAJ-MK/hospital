from django.urls import path
from . import views
app_name='departments_app'

urlpatterns = [
   path('departments/', views.departments_list,name='departments_list'),
   
   path('eye/', views.eye_list, name='eye_list'),
   path('neuro/', views.neuro_list, name='neuro_list'),
   path('cardiac/', views.cardiac_list,name='cardiac_list'),
   path('heart/', views.heart_list,name='heart_list'),
   path('Osteoporosis/', views.Osteoporosis_list,name='Osteoporosis_list'),
   path('ent/', views.ent_list,name='ent_list'),
   
   
   
]
