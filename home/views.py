from django.shortcuts import render

from home.models import Patient

# Create your views here.
def home_view(request):
    patients = Patient.objects.all()
    return render(request, 'index.html', {'patients': patients})

def about_view(request):
    return render(request, 'about.html',)
def help_view(request):
    return render(request, 'help.html',)