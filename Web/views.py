from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import *
from .models import *
from django.contrib.auth import login as auth_login, authenticate,logout
from django.core.paginator import Paginator
import datetime
from rest_framework import generics
from .serializers import *
# Create your views here.
def create_task(request):
    if request.method == 'POST':
        form = To_do_form(request.POST)
        if form.is_valid():
            x = datetime.date.today()
            task_date = request.POST.get('date')
            date = datetime.datetime.strptime(task_date, "%Y-%m-%d").date()
            if x > date:  
                task = form.save(commit=False)
                task.user = request.user  
                task.save()  
                return redirect('task_list')
            else:
                errors= ["Дата в будущем"]
                return render(request, "create_task.html", {'form': form, 'errors': errors})
    else:
        form = To_do_form()

    return render(request, 'create_task.html', {'form': form,'title':'Создание задачи'})

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'Ваш аккаунт был успешно создан!')
            return redirect('auth')  
    else:
        form = RegistrationForm()
    
    return render(request, 'register.html', {'form': form})
def login_view(request):
    if request.method == 'POST':
        form = Login_Form(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth_login(request, user)
                return redirect('home')
            else:
                errors= ["Неверно введён логин или пароль."]
                return render(request, "auth.html", {'form': form, 'errors': errors})
    else:
        form = Login_Form()

    return render(request, "auth.html", {'form': form})
def logout_view(request):
    print(f"Logging out: {request.user}")
    logout(request)
    return redirect('home')
def home(req):
    return render(req,'home.html',{'title':'Home_page'})
def task_list(request,username=None):
    To_do_objects = To_do.objects.filter(user=request.user)
    form = search(request.GET)  
    message = ""

    if form.is_valid():  
        search_query = form.cleaned_data.get('search_query')  

        if search_query:
            To_do_objects = To_do_objects.filter(title__icontains=search_query)  
        else:
            message = "Введите запрос для поиска."
        if not To_do_objects:
            message = "Задачи по вашему запросу не найдены."
    if username:
        user = get_object_or_404(User, username=username)
    else:
        user = request.user
    paging = Paginator( To_do_objects,
                        per_page=5,
                        orphans=0,
                        allow_empty_first_page=True )
    page_num = 1  
    if 'page' in request.GET:
        page_num = request.GET['page']   
    page = paging.page( page_num )
    if len(page.object_list) > 0:
        task = page.object_list[0]
    else:
        task = None

    return render(request, 'task_list.html', {'tasks': page.object_list,'title':f'Список задач - {page_num} страница','page' : page,'user':user,'task': task,"form": form, "message": message})
def edit_task(request,task_id):
    entry = get_object_or_404(To_do, pk=task_id, user=request.user)
    if request.method == "POST":
        form = To_do_form(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = To_do_form(instance=entry)

    return render(request, 'edit.html', {'form': form, 'task': entry})
def delete_task(request, task_id):
    task = get_object_or_404(To_do, id=task_id, user=request.user)  
    task.delete()  
    return redirect('task_list')

class ToDoListView(generics.ListAPIView):
    queryset = To_do.objects.all()
    serializer_class = To_do_serializer