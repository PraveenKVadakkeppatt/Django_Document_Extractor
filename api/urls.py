from django.urls import path
from docs import views

urlpatterns = [
    path('add_document',views.add_document, name='add_document'),
]
