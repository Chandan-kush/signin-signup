from django.shortcuts import render,redirect
from .forms import EmpForm
from .models import Student
# Create your views here.
def add(request):
      empForm=EmpForm()
      return render(request,'add.html',{'empForm':empForm})
def insert(request):
      if request.method=="POST":
          empForm=EmpForm(request.POST)
          if empForm.is_valid():
             empForm.save()
             return redirect('show')
          else:
            return render(request, 'add.html', {'empForm': empForm})
      
      return redirect('add')
def show(request):
      employees=Student.objects.all()
      return render(request,'show.html',{'employees':employees})
def edit(request,eid):
      emp=Student.objects.get(eid=eid)
      form = EmpForm(instance=emp) 
      return render(request, 'edit.html', {'empForm': form, 'emp': emp})
def update(request,eid):
      if request.method=='POST':
            emp=Student.objects.get(eid=eid)
            form=EmpForm(request.POST,instance=emp) 
            if form.is_valid():
                  form.save()
                  return redirect('show')
            else:
                 return render(request, 'edit.html', {'empForm': form, 'emp': emp})
def delete(request,eid):
      emp=Student.objects.get(eid=eid)
      emp.delete()
      return redirect('show')

        
   

