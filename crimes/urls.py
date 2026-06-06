
from django.urls import path,include
from . import views

urlpatterns = [
path('api/',views.crimelist,name='api'),
path('',views.map,name='home'),
path('heatmap/',views.heatmap,name='heatmap'),
path('dashboard/',views.dashboard,name='dashboard')
]
