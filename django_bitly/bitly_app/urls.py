from django.urls import path
from .views import index, root_link, add_link
urlpatterns = [
    path('', index, name='home'),
    path('<str:link_slug>/', root_link, name='root_link'),
    path('link/add/', add_link, name='add_link'),
]