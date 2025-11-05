from django.urls import path
from authapp import views

urlpatterns = [
    path('',views.Home,name="Home"),
    path('signup/',views.signup,name="signup"),
    path('login/',views.handlelogin,name="handlelogin"),
    path('logout/',views.handlelogout,name="handlelogout"),
    path('contact/',views.contact,name="contact"),
    path('join/',views.enroll,name="enroll"),
    path('profile/',views.profile,name="profile"),
    path('enroll/add/', views.add_enrollment, name='add_enrollment'),
    path('enroll/edit/<int:pk>/', views.edit_enrollment, name='edit_enrollment'),
    path('enroll/delete/<int:pk>/', views.delete_enrollment, name='delete_enrollment'),
    path('chatbot/', views.chatbot_reply, name='chatbot_reply'),
    path('gallery/', views.gallery, name='gallery'),
    path('about/',views.about,name='about'),
    path('payment/', views.payment_page, name='payment'),
    path('payment_success/', views.payment_success, name='payment_success'),
    path('payment_confirmation/', views.payment_confirmation, name='payment_confirmation'),
    path('services/',views.services,name='services'),
    path('subscribe/',views.subscribe,name='subscribe')

]
