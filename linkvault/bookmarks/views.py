from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Bookmark
from .forms import BookmarkForm
from django.contrib import messages
from django.db import transaction
from django.contrib.auth.models import User
from django.views.decorators.http import require_POST



@login_required
def dashboard(request):

    bookmarks = Bookmark.objects.filter(
        user=request.user
    ).order_by('-created_at')

    total_bookmarks = bookmarks.count()

    max_bookmarks = 5

    available_slots = max_bookmarks - total_bookmarks

    usage_percentage = (total_bookmarks / max_bookmarks) * 100

    context = {
        'bookmarks': bookmarks,
        'total_bookmarks': total_bookmarks,
        'max_bookmarks': max_bookmarks,
        'available_slots': available_slots,
        'usage_percentage': usage_percentage,
    }

    return render(request, 'bookmarks/dashboard.html', context)


@login_required
def add_bookmark(request):

    total_bookmarks = Bookmark.objects.filter(
        user=request.user
    ).count()

    if total_bookmarks >= 5:
        messages.error(
            request,
            'You can only save a maximum of 5 bookmarks.'
        )
        return redirect('dashboard')

    if request.method == 'POST':

        form = BookmarkForm(request.POST)

        if form.is_valid():

            with transaction.atomic():

                User.objects.select_for_update().get(
                    pk=request.user.pk
                )

                if Bookmark.objects.filter(
                    user=request.user
                ).count() >= 5:

                    messages.error(
                        request,
                        'Your vault is full.'
                    )
                    return redirect('dashboard')

                bookmark = form.save(commit=False)

                bookmark.user = request.user

                bookmark.save()

            messages.success(
                request,
                'Bookmark added successfully!'
            )

            return redirect('dashboard')

    else:
        form = BookmarkForm()

    context = {
        'form': form,
        'available_slots': 5 - total_bookmarks,
    }

    return render(
        request,
        'bookmarks/bookmark_form.html',
        context
    )


@login_required
def edit_bookmark(request, pk):

    bookmark = get_object_or_404(
        Bookmark,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = BookmarkForm(
            request.POST,
            instance=bookmark
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Bookmark updated successfully!'
            )

            return redirect('dashboard')

    else:

        form = BookmarkForm(instance=bookmark)

    context = {
        'form': form,
        'bookmark': bookmark,
        'is_edit': True,
    }

    return render(
        request,
        'bookmarks/bookmark_form.html',
        context
    )


@login_required
@require_POST
def delete_bookmark(request, pk):

    bookmark = get_object_or_404(
        Bookmark,
        pk=pk,
        user=request.user
    )

    bookmark.delete()

    messages.success(
        request,
        'Bookmark deleted successfully!'
    )

    return redirect('dashboard')