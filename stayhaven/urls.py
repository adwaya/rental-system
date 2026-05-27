"""
URL configuration for stayhaven project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from rental import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('api/home/', views.home_api, name='home_api'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('properties/', views.property_list, name='properties'),
    path('add-property/', views.add_property, name='add_property'),
    path('search/', views.search_property, name='search_property'),
    path('map/', views.map_view, name='map'),
    path('favorite/<int:property_id>/', views.add_favorite, name='add_favorite'),
    path('recommend/<int:property_id>/', views.recommend_properties, name='recommend'),
    path('api/properties/', views.property_api, name='property_api'),
    path('property/<int:property_id>/', views.property_detail, name='property_detail'),
    path('contact/<int:owner_id>/', views.contact_owner, name='contact_owner'),
    path('chat/<int:user_id>/', views.chat_view, name='chat'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('admin/properties/', views.admin_properties, name='admin_properties'),
    path('approve/<int:property_id>/', views.approve_property, name='approve_property'),
    path('owner-dashboard/', views.owner_dashboard, name='owner_dashboard'),
    path('nearby/', views.nearby_properties, name='nearby'),
    path('favorites/', views.favorite_list, name='favorites'),
    path('review/<int:property_id>/', views.add_review, name='review'),
    path('payment/<int:property_id>/', views.payment, name='payment'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)