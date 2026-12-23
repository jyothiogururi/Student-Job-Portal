from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path('login/', views.student_login, name='login'),

    path('logout/', views.student_logout, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('jobs/', views.jobs, name='jobs'),

    path(
        'apply/<int:job_id>/',
        views.apply_job,
        name='apply_job'
    ),

    path(
        'my-applications/',
        views.my_applications,
        name='my_applications'
    ),
]