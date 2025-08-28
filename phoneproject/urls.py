"""
URL configuration for phoneproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path,include
from mobile import views
from converter import views as p1
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from mobile.views import CategoryViewSet,ProductsViewSet
router=DefaultRouter()
router.register(r'category',CategoryViewSet)
router.register(r'product',ProductsViewSet)
urlpatterns = [
    path("",views.Landpage,name='landpage'),
    path('admin/', admin.site.urls),
    path('welcome/',views.Welcome),
    path('getdata/d/',views.Getdata),
    path('senddata/<str:name>/',views.datasend),
    path('add/<int:d1>/<int:d2>',views.Add),
    path('example/<str:p1>/<str:p2>/<str:p12>/',views.example),
    path('runindex/',views.runindex),
    path('aboutus/',views.Aboutus,name='aboutus'),
    path('blog/',views.blog,name='blog'),
    path('getphone/',views.GetphoneMenue,name='getphone'),
    path('invoice/',views.invoice,name="invioce"),
    path('api/',include(router.urls)),
    path('convert_cueruuncy/',p1.convert_currency,name='convert_currancy'),


] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
