from django.urls import path
from .import views
urlpatterns =[
    path('register/',views.reg,name='register/'),
    path('login/',views.login,name='login'),
    path('get/',views.get_date,name='get'),
    path('delete/',views.delete_data,name='delete'),
    path('update/',views.update_data,name='update'),

]