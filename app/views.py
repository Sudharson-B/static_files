from django.shortcuts import render

# Create your views here.
def basicstatic(request):
    return render(request,'basicstatic.html')