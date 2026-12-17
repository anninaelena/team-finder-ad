from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.core.paginator import Paginator

from .forms import RegisterForm, LoginForm, ProfileForm, ChangePasswordForm

User = get_user_model()


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            User.objects.create_user(
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                name=form.cleaned_data['name'],
                surname=form.cleaned_data['surname'],
            )
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
            )
            if user is not None:
                login(request, user)
                return redirect('project_list')
            form.add_error(None, 'Неверный имейл или пароль')
    else:
        form = LoginForm()
    return render(request, 'users/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('project_list')


def participants(request):
    users = User.objects.order_by('id')
    active_filter = request.GET.get('filter')

    if active_filter and request.user.is_authenticated:
        me = request.user
        if active_filter == 'owners-of-favorite-projects':
            pids = me.favorites.values_list('id', flat=True)
            users = users.filter(owned_projects__id__in=pids).distinct()
        elif active_filter == 'owners-of-participating-projects':
            pids = me.participated_projects.values_list('id', flat=True)
            users = users.filter(owned_projects__id__in=pids).distinct()
        elif active_filter == 'interested-in-my-projects':
            pids = me.owned_projects.values_list('id', flat=True)
            users = users.filter(favorites__id__in=pids).distinct()
        elif active_filter == 'participants-of-my-projects':
            pids = me.owned_projects.values_list('id', flat=True)
            users = users.filter(participated_projects__id__in=pids).distinct()

    paginator = Paginator(users, 12)
    page_obj = paginator.get_page(request.GET.get('page'))
    query_prefix = f'filter={active_filter}&' if active_filter else ''

    return render(request, 'users/participants.html', {
        'page_obj': page_obj,
        'active_filter': active_filter,
        'query_prefix': query_prefix,
    })


def user_details(request, user_id):
    user = get_object_or_404(User, id=user_id)
    return render(request, 'users/user-details.html', {'user': user})


@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('user_details', user_id=request.user.id)
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'users/edit_profile.html', {'form': form})


@login_required
def change_password(request):
    if request.method == 'POST':
        form = ChangePasswordForm(request.POST, user=request.user)
        if form.is_valid():
            request.user.set_password(form.cleaned_data['new_password1'])
            request.user.save()
            update_session_auth_hash(request, request.user)
            return redirect('user_details', user_id=request.user.id)
    else:
        form = ChangePasswordForm(user=request.user)
    return render(request, 'users/change_password.html', {'form': form})