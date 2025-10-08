from django.shortcuts import render, HttpResponse

# Create your views here.
def index(request):
    context = {
        'movies': ['Mission Impossible', 'Hangover1', 'Hangover2', 'Hangover3']
    }
    return render(request, 'movies_app/index.html', context)


def about(request):
    return render(request, 'movies_app/about.html', {})