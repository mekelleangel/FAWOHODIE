from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def account_settings(request):
    """
    Display the current user's settings
    """

    current_user = request.user
    return render(request, 'account_settings.html', {'user': current_user})
