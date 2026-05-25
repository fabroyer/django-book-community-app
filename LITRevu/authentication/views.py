from django.shortcuts import redirect, render
from django.contrib.auth import login, authenticate, logout
from . import forms
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required


def logout_user(request):
    """
    Logs out the user.

    Parameters:
        request: HTTP request object containing all request information.

    Returns:
        Redirects the user to the login page.
    """

    logout(request)
    return redirect('login')


def login_page(request):
    """
    Logs in a user.

    Parameters:
        request: HTTP request object, containing all request information.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    form = forms.LoginForm()
    message = ''
    if request.method == 'POST':
        form = forms.LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],
            )
            if user is not None:
                login(request, user)
                return redirect('home')
        message = 'Identifiants invalides.'
    return render(request, 'authentication/login.html', context={'form': form, 'message': message})


def sign_up(request):
    """
    Registers a new user.

    Parameters:
        request: HTTP request object, containing all request information.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            login(request, user)
            return redirect('home')
    return render(request,
                  'authentication/register.html',
                  context={'form': form})
