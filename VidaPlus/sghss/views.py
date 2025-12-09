from django.shortcuts import render


def site_home(request):
    """Home institucional pública."""
    return render(request, "home.html")
