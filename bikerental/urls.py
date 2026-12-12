from django.urls import path
from .import views

urlpatterns = [
    path('',views.login,name="login"),
    path('login_process/',views.login_process,name="login_process"),
    path('add_bike/',views.add_bike, name="add_bike"),
    path("add_bike_process/" ,views.add_bike_process,name="add_bike_process"),
    path('view_bike/',views.view_bike,name="view_bike"),
    path('delete_bike/<int:id>/',views.delete_bike,name='delete_bike'),
    path('edit_bike/<int:id>/',views.edit_bike,name="edit_bike"),
    path('edit_bike_process/<int:id>/',views.edit_bike_process,name="edit_bike_process"),
    
]
