from django.shortcuts import render,redirect
from .models import taskregister
# Create your views here.

def Home(request):
    total_task=taskregister.objects.count()
    return render(request,'Home.html',{'total_task':total_task})


def Register(request):
    if request.method =="POST":
        Topic = request.POST.get('Topic')
        Description=request.POST.get('Description')
        taskregister.objects.create(Topic=Topic,Description=Description) 
        
        return render(request,'Register.html')
   
    return render(request,'Register.html')

def Display(request):
    records=taskregister.objects.all()
    return render(request,'Display.html',{'records':records})


def Delete(request, id):
    task = taskregister.objects.get(id=id)
    if request.method == "POST" and request.POST.get("status") == "Completed":
        task.delete()
    return redirect('Display') 

def displayview(request,id):
    record=taskregister.objects.get(id=id)
    return render(request,'Displayview.html',{'record':record})

 

def Update(request,id):
    record=taskregister.objects.get(id=id)
    if request.method =="POST":
       record.Topic = request.POST.get('Topic')
       record.Description=request.POST.get('Description')
       record.save()
       return redirect('Display')
    return render(request,'Update.html',{'record':record})