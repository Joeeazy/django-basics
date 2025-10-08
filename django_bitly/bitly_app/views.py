from django.shortcuts import render, HttpResponse, get_object_or_404, redirect
from django.urls import reverse
from .models import Link
from .forms import LinkForm

# Create your views here.

# cook the url shortner thing
def index(request):
    links = Link.objects.all()
    context = {
        'my_links' : links
    }
    return render(request, 'bitly_app/index.html', context)


def root_link(request, link_slug):
    link = get_object_or_404(Link, slug=link_slug)
    link.click() # increment the clicks
    return redirect(link.url) # redirect to the original url


def add_link(request):
    if request.method == 'POST':
        # form has data
        form = LinkForm(request.POST)
        if form.is_valid():
            #save data and redirect user to homepage
            form.save()
            return redirect(reverse('home'))
    else:
        # form is empty
        form = LinkForm()
    context = {
        'form' : form
    }
    return render(request, 'bitly_app/add_link.html', context)