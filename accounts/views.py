from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def login_view(request):

    if request.user.is_authenticated:
        if request.user.role == 'ADMIN':
            return redirect('admin_dashboard')
        return redirect('staff_dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.role == 'ADMIN' or user.role == 'STAFF':

                login(request, user)

                if user.role == 'ADMIN':
                    return redirect('admin_dashboard')

                return redirect('staff_dashboard')

            messages.error(request, 'Invalid user role.')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html')

@login_required
def logout_view(request):

    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('login')