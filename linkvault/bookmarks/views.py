from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Bookmark


@login_required
def dashboard(request):
    bookmarks = Bookmark.objects.filter(user=request.user)

    return render(request, 'bookmarks/dashboard.html', {
        'bookmarks': bookmarks
    })