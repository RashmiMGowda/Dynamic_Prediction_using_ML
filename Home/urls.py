from django.urls import path
from . import views
app_name='Home'

urlpatterns = [
    path('',views.login,name='login'),
    path('register/',views.register,name='register'),
    path('home/', views.homePage,name='homePage'),
    path('home/selectfeatures/',views.selectfeatures, name='selectfeatures'),
    path('home/<int:dataid>',views.featureselection , name='featureSelection'),
    path('home/predict/<int:predictid>', views.predict, name='predict'),
]