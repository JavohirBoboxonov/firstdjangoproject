from django.urls import path
from .views import detail, home, create_laptop, delete_laptop

urlpatterns = [
    path('', home, name='home'),
    path('detail/<int:laptop_id>/', detail, name='detail'),
    path('create/', create_laptop, name='create'),
    path('delete/<int:laptop_id>/', delete_laptop, name='delete'),
]