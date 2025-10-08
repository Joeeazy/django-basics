from django.urls import path
from .views import TripList, TripCreateView, TripUpdateView, TripDeleteView, TripDetailView, NoteDetailView, NoteListView, NoteCreateView, NoteUpdateView, NoteDeleteView

urlpatterns = [
    path('', TripList, name="trip-list" ),
    path('note/', NoteListView.as_view(), name="note-list" ),
    path('trip/create/', TripCreateView.as_view(), name="trip-create" ),
    path('trip/<int:pk>/', TripDetailView.as_view(), name="trip-detail" ),
    path('trip/<int:pk>/update/', TripUpdateView.as_view(), name="trip-update" ),
    path('trip/<int:pk>/delete/', TripDeleteView.as_view(), name="trip-delete" ),
    path('note/create/', NoteCreateView.as_view(), name="note-create" ),
    path('note/<int:pk>/', NoteDetailView.as_view(), name="note-detail" ),
    path('note/<int:pk>/update', NoteUpdateView.as_view(), name="note-update" ),
    path('note/<int:pk>/delete', NoteDeleteView.as_view(), name="note-delete" ),
]