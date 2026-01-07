from django.shortcuts import render
from origin.views.decorators import login_prohibited


@login_prohibited
def welcome(request):
    """Display the application's start/welcome screen."""

    return render(request, 'welcome.html')