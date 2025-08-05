
from django.contrib import admin
from django.urls import path
from Teslapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),

    path('cart/',views.cart,name='cart'),

    path('checkout/',views.checkout,name='checkout'),

    path('spage/',views.spage,name='spage'),

    path('plist',views.plist,name='plist'),

    path('wlist',views.wlist,name='wlist'),

    path('pdetail',views.pdetail,name='pdetail'),

]

