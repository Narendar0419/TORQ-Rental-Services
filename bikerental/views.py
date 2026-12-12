from django.shortcuts import render,redirect
from .models import bike
# Create your views here.

def login(request):
    return render(request,'login.html')

def login_process(request):
    username=request.POST.get('text10')
    password=request.POST.get('text11')
    if username=="admin" and password=="admin123":
        return redirect('view_bike')
    else:
        return render(request,'login.html')

def add_bike(request):
    return render(request,'add_bike.html')

def add_bike_process(request):
    brand=request.POST.get('text1')
    bike_name=request.POST.get('text2')
    bike_num=request.POST.get('text3')
    model=request.POST.get('text4')
    rent_per_day=request.POST.get('text5')
    
    bike1=bike(brand=brand , bike_name=bike_name, bike_num=bike_num ,
               model=model , rent_per_day=rent_per_day)
    bike1.save()
    
    return redirect('view_bike')


def view_bike(request):
    records=bike.objects.all()
    template={"bike_records":records}
    return render(request , 'view_bike.html' , template)


def delete_bike(request,id):
    bike.objects.get(id=id).delete()
    return redirect('view_bike')

def edit_bike(request,id):
    records=bike.objects.get(id=id)
    return render(request,'edit_bike.html',{"bike_records":records })

def edit_bike_process(request,id):
    
        brand=request.POST.get('text1')
        bike_name=request.POST.get('text2')
        bike_num=request.POST.get('text3')
        model=request.POST.get('text4')
        rent_per_day=request.POST.get('text5')
        
        bike.objects.filter(id=id).update(
            brand=brand , bike_name=bike_name , bike_num=bike_num ,
            model=model , rent_per_day=rent_per_day
        )

        return redirect('view_bike')
