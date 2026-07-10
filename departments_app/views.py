from django.shortcuts import render

def departments_list(request):
    return render(request, "departments.html",)

def eye_list(request):
    return render(request, "eye_care.html")
def neuro_list(request):
    return render(request, "neuro.html")
def cardiac_list(request):
    return render(request, "cardiac_care.html",)
def heart_list(request):
    return render(request, "heart_care.html",)
def Osteoporosis_list(request):
    return render(request, "Osteoporosis.html",)
def ent_list(request):
    return render(request, "ent.html",)



