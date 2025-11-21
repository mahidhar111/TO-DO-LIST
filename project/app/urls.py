from django.urls import path

from .import views

urlpatterns = [
    path('',views.Home,name='Home'),
    path('Register/',views.Register,name='Register'),
    path('Display/',views.Display,name='Display'),
    path('Delete/<int:id>/',views.Delete,name='delete'),
    path('Update/<int:id>/',views.Update,name='update'),
    path('Displayview/<int:id>/',views.displayview,name='Displayview')
]