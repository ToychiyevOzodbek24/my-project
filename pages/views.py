from django.shortcuts import render

def index(request):
    return render(request, 'pages/index.html')

def hobby(request):
    return render(request, 'pages/hobby.html')

def teacher(request):
    return render(request, 'pages/teacher.html')

