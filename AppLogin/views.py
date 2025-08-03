from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from AppLogin.forms import UserProfileChange, signupForm , profile_pic
def signup(request):
    form = signupForm()
    registered = False
    
    if request.method == 'POST':
        form = signupForm(data=request.POST)
        if form.is_valid():
            form.save()
            registered = True
    
    dict = {'form': form, 'registered': registered}
    return render(request, 'AppLogin/signup.html', context=dict)

def login_user(request):
    form = AuthenticationForm()
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return HttpResponseRedirect(reverse('index'))
    return render(request, 'AppLogin/login.html', context={'form': form})        
@login_required         
def logout_user(request):
    logout(request)
    return HttpResponseRedirect(reverse('index'))
@login_required
def profile(request):
        return render(request, 'AppLogin/profile.html', context={})

@login_required

def user_change(request):
    current_user = request.user
    form = UserProfileChange(instance=current_user)
    if request.method == 'POST':
        form = UserProfileChange(request.POST, instance=current_user)
        if form.is_valid():
            form.save()
            form= UserProfileChange(instance=current_user)
    return render(request, 'AppLogin/change_profile.html',context= {'form': form})

@login_required
def password_change(request):
    current_user = request.user
    form = PasswordChangeForm(user=current_user)
    if request.method == 'POST':
        form = PasswordChangeForm(user=current_user, data=request.POST)
        if form.is_valid():
            form.save()
    return render(request, 'AppLogin/change_password.html', context={'form': form})

@login_required
def pro_picture_change(request):
    form=profile_pic()
    if request.method == 'POST':
        form = profile_pic(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            HttpResponseRedirect(reverse('AppLogin:profile'))
    return render(request, 'AppLogin/pro_pic_change.html', context={'form': form})

@login_required
def pro_picture_change_again(request):
    form = profile_pic(instance=request.user.user_profile)
    if request.method == 'POST':
        form = profile_pic(request.POST, request.FILES, instance=request.user.user_profile)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('AppLogin:profile'))
    return render(request, 'AppLogin/pro_pic_change.html', context={'form': form})