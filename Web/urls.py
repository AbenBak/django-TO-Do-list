from django.urls import path
from .views import *
urlpatterns=[
    path('',home,name='home'),
    path('auth/',login_view,name='auth'),
    path('reg/',register,name='reg'),
    path('logout/',logout_view,name='logout'),
    path('create_task/',create_task,name='create_task'),
    path('task_list/',task_list,name='task_list'),
    path('edit/<int:task_id>/', edit_task, name='edit_task'),
    path('delete/<int:task_id>/', delete_task, name='delete_task'),
    path('api/todos/', ToDoListView.as_view(), name='api'),
]