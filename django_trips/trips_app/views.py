from django.shortcuts import render
from django.views.generic import TemplateView, ListView, CreateView, DetailView, UpdateView, DeleteView
from .models import Trip, Note
from django.urls import reverse_lazy
# Create your views here.

class TripListView(ListView):
    model = Trip
    # looks for template model_list.html -> trip_list.html

def TripList(request):
    trips = Trip.objects.filter(owner=request.user)
    context = {
        'trips': trips
    }

    return render(request, 'trips_app/trip_list.html', context)

class TripCreateView(CreateView):
    model = Trip
    fields = ['city', 'country', 'start_date', 'end_date']
    success_url = reverse_lazy("trip-list")

    def form_valid(self, form):
        #owner_field=logged in user
        form.instance.owner = self.request.user
        return super().form_valid(form)

class TripDetailView(DetailView):
    model = Trip

    # show data stored on trip -> have notes
    def get_context_data(self, **kwargs):
        # get current trip
        context = super().get_context_data(**kwargs)
        #add notes to the context
        trip = context['object']
        notes = trip.notes.all()
        context['notes'] = notes
        return context

class TripUpdateView(UpdateView):
    model = Trip
    success_url = reverse_lazy("trip-list")
    fields = ['city', 'country', 'start_date', 'end_date']
    def form_valid(self, form):
        #owner_field=logged in user
        form.instance.owner = self.request.user
        return super().form_valid(form)
    #template model_form -> trip_form

class TripDeleteView(DeleteView):
    model = Trip
    success_url = reverse_lazy("trip-list")


class NoteDetailView(DetailView):
    model = Note

class NoteListView(ListView):
    model = Note

    def get_queryset(self):
        queryset = Note.objects.filter(trip__owner=self.request.user)
        return queryset

class NoteCreateView(CreateView):
    model = Note
    success_url = reverse_lazy("note-list")
    fields = "__all__"

    def get_form(self):
        form = super(NoteCreateView, self).get_form()
        trips = Trip.objects.filter(owner=self.request.user)
        form.fields['trip'].queryset = trips

        return form

class NoteUpdateView(UpdateView):
    model = Note
    success_url = reverse_lazy("note-list")
    fields = "__all__"

    def get_form(self):
        form = super(NoteUpdateView, self).get_form()
        trips = Trip.objects.filter(owner=self.request.user)
        form.fields['trip'].queryset = trips

        return form

class NoteDeleteView(DeleteView):
    model = Note
    success_url = reverse_lazy("note-list")
    # no template needed -> send a post request to this url