"""
URL configuration for Chemist_WareHouse project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from App1 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',views.showHome,name='home'),
    path('register/',views.showRegister,name='register'),
    path('save_User/',views.saveUser_Details,name='save_User'),
    path('login/',views.showLogin,name='login'),
    path('oLogin/',views.showOlogin,name='O_login'),
    path('after_login',views.showAfter_Login,name='after'),
    path('m_details/',views.showM_Details,name='m_details'),
    path('update/<int:id>',views.showUpdate,name='update'),
    path('update_rec/<int:id>',views.showUpdate_Rec,name='update_rec'),
    path('delete/<int:id>',views.showDelete,name='delete'),
    path('insert_Med/',views.insert_Medicine,name='insert'),
    path('save_Med/',views.saveMed_Details,name='save_Med'),
    path('cLogin/',views.showClogin,name='C_login'),
    path('order1/',views.showOrder1,name='order1'),
    path('search',views.showSearch,name='search'),
    path('order/',views.showOrder,name='order'),
    path('order2/',views.showOrder2,name='order2'),
    path('difflam_Plus/',views.showDifflam,name='difflam'),
    path('Nexium/',views.showNexium,name='Nexium'),
    path('Nurofen_Ibuprofen/',views.showNurofen_Ibuprofen,name='Nurofen Ibuprofen'),
    path('Panadol_Paracetamol/',views.showPanadol_Paracetamol,name='Panadol Paracetamol'),
    path('Panamax/',views.showPanamax,name='Panamax'),
    path('Robitussin/',views.showRobitussin,name='Robitussin'),
    path('Sambucol',views.showSambucol,name='Sambucol'),
    path('Savlon_Antiseptic_Cream/',views.showSavlon_Antiseptic_Cream,name='Savlon Antiseptic Cream'),
    path('Strepsils/',views.showStrepsils,name='Strepsils'),
    path('Vicks_VapoDrops/',views.showVicks_VapoDrops,name='Vicks VapoDrops'),
    path('addOpr/',views.showAddOpr,name='Add_Opr'),
    path('save_Opr/',views.saveOpr_Details,name='save_Opr'),
    path('buy/<int:Mid>',views.showBuy,name='buy'),
    path('buy2/',views.showBuy2,name='buy2'),
    path('payment/',views.showPayment,name='payment')
]
