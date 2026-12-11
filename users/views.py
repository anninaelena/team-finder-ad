from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, get_user_model

def user_list(request):
    User = get_user_model()
    users = User.objects.all()
    return render(request, 'users/participants.html', {'users': users})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('project_list')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def profile_view(request, username):
    User = get_user_model()
    user = get_object_or_404(User, username=username)
    return render(request, 'users/profile.html', {'user': user})