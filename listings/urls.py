from django.urls import path
from . import views

urlpatterns = [
    path('types', views.PropertyTypeListView.as_view()),
    path('properties', views.PropertyListView.as_view()),
    path('load_all_data', views.load_all_data),
    path('property/<int:property_id>/', views.property_detail),
    path('reservation', views.create_reservation),
    path('newsletter', views.newsletter),
    path('customer_message', views.customer_message),
    path('translations', views.translations),
]
