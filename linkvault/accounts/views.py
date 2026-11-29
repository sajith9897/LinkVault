from django.shortcuts import render, redirect
from .forms import SignupForm, EditProfileForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from bookmarks.models import Bookmark, Activity
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.core.paginator import Paginator

# User creation
def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = SignupForm()

    return render(request, 'accounts/signup.html', {'form': form})


# User login, validation
def signin(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})

# logout
@login_required
@require_POST
def signout(request):

    logout(request)

    messages.success(request, 'Successfully logged out!')

    return redirect('login')    

@login_required
def profile(request):

    total_bookmarks = Bookmark.objects.filter(
        user=request.user
    ).count()

    max_bookmarks = 5

    available_slots = max_bookmarks - total_bookmarks

    usage_percentage = (
        total_bookmarks / max_bookmarks
    ) * 100

    context = {
        'total_bookmarks': total_bookmarks,
        'max_bookmarks': max_bookmarks,
        'available_slots': available_slots,
        'usage_percentage': usage_percentage,
    }

    return render(
        request,
        'accounts/profile.html',
        context
    )

@login_required
def edit_profile(request):

    if request.method == 'POST':

        form = EditProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Profile updated successfully!'
            )

            return redirect('profile')

    else:

        form = EditProfileForm(instance=request.user)

    return render(
        request,
        'accounts/edit_profile.html',
        {'form': form}
    )

@login_required
def change_password(request):

    if request.method == 'POST':

        form = PasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(request, user)

            messages.success(
                request,
                'Password changed successfully!'
            )

            return redirect('profile')

    else:

        form = PasswordChangeForm(request.user)

    return render(
        request,
        'accounts/change_password.html',
        {'form': form}
    )

@login_required
def activity(request):

    activities = Activity.objects.filter(
        user=request.user
    )

    total_added = activities.filter(action='added').count()
    total_edited = activities.filter(action='edited').count()
    total_deleted = activities.filter(action='deleted').count()

    action = request.GET.get('action', 'all')

    if action in ['added', 'edited', 'deleted']:
        activities = activities.filter(action=action)
    else:
        action = 'all'

    paginator = Paginator(activities, 10)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'activities': page_obj,
        'page_obj': page_obj,
        'total_added': total_added,
        'total_edited': total_edited,
        'total_deleted': total_deleted,
        'selected_action': action,
    }

    return render(
        request,
        'accounts/activity.html',
        context
    )