from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Q, Count

from .models import Job, JobApplication


# STUDENT REGISTRATION
# HOME PAGE

def home(request):
    return render(request, 'students/home.html')

def register(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get(
            'confirm_password', ''
        )

        if not username or not email or not password:
            messages.error(request, 'All fields are required.')

        elif password != confirm_password:
            messages.error(request, 'Passwords do not match.')

        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')

        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')

        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            login(request, user)

            return redirect('dashboard')

    return render(request, 'students/auth.html')


# STUDENT LOGIN

def student_login(request):

    if request.method == 'POST':

        username = request.POST.get('username', '')
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'students/auth.html')


# STUDENT LOGOUT

@login_required
@require_POST
def student_logout(request):

    logout(request)

    return redirect('home')


# STUDENT DASHBOARD

@login_required
def dashboard(request):

    applications = JobApplication.objects.filter(
        student=request.user
    ).select_related('job').order_by('-applied_date')

    total_applications = applications.count()

    shortlisted = applications.filter(
        status='Shortlisted'
    ).count()

    context = {
        'student': request.user,
        'applications': applications,
        'total_applications': total_applications,
        'shortlisted': shortlisted,
        'total_jobs': Job.objects.count(),
    }

    return render(
        request,
        'students/dashboard.html',
        context
    )


# JOB LISTINGS

def jobs(request):

    data = Job.objects.all()

    search = request.GET.get('search', '').strip()
    location = request.GET.get('location', '').strip()

    if search:
        data = data.filter(
            Q(title__icontains=search) |
            Q(company__icontains=search) |
            Q(description__icontains=search)
        )

    if location:
        data = data.filter(location__icontains=location)

    applied_job_ids = []

    if request.user.is_authenticated:
        applied_job_ids = list(
            JobApplication.objects.filter(
                student=request.user
            ).values_list('job_id', flat=True)
        )

    context = {
        'jobs': data,
        'search': search,
        'location': location,
        'applied_job_ids': applied_job_ids,
    }

    return render(
        request,
        'students/jobs.html',
        context
    )


# APPLY FOR JOB

@login_required
@require_POST
def apply_job(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    application, created = JobApplication.objects.get_or_create(
        student=request.user,
        job=job
    )

    if created:
        messages.success(
            request,
            'Application submitted successfully!'
        )
    else:
        messages.info(
            request,
            'You have already applied for this job.'
        )

    return redirect('my_applications')


# MY APPLICATIONS

@login_required
def my_applications(request):

    applications = JobApplication.objects.filter(
        student=request.user
    ).select_related('job').order_by('-applied_date')

    return render(
        request,
        'students/my_applications.html',
        {'applications': applications}
    )