from django.urls import path
from main import views
urlpatterns = [
    path('', views.admission),
    path('enquiry/', views.enquiry),
    path('fees/', views.fee_filter, name='filter'),
]