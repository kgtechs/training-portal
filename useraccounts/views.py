from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import auth
from django.conf import settings

from django.contrib.auth.decorators import login_required

# Create your views here.


def register_user(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(settings.LOGIN_URL)
        else:
            raise Exception("Form does not submitted with valid data.")

    usercreationform = UserCreationForm()

    context = {
        'form': usercreationform
    }
    return render(request=request, template_name="useraccounts/register-user.html", context=context)



def login_user(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, request.POST)

        if form.is_valid():
            user = form.get_user()
            auth.login(request=request, user=user)
            return redirect("course-details")
        else:
            return redirect(settings.LOGIN_URL)

    form = AuthenticationForm()
    context = {
        'form': form
    }
    return render(request=request, template_name='useraccounts\login-user.html', context=context)


@login_required(login_url=settings.LOGIN_URL)
def logout_user(request):
    if request.user.is_authenticated:    
        auth.logout(request)
        return redirect(settings.LOGIN_URL)
