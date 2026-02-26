from django.shortcuts import render,redirect
from .models import Operators,Medicine,Users


# Create your views here.
def showHome(request):
    return render(request,'home.html')

def showRegister(request):
    return render(request,'register.html')

def saveUser_Details(request):
    Phno = request.POST.get('phno')
    Pwd = request.POST.get('pwd')
    if len(Phno)==10:
        if len(Pwd)<=10:
            U_Data = Users(User_Phno=Phno,Password=Pwd)
            U_Data.save()
            # res='Registered successfully'
            return redirect('C_login')
        else:
            res = 'Password length must be less than or equals to 10 characters only'
            return render(request,'register.html',{'res':res})
    else:
        res = 'Phone Number must be 10 characters'
        return render(request,'register.html',{'res':res})


def showLogin(request):
    return render(request,'login.html')
def showClogin(request):
    return render(request,'clogin.html')

def showOrder(request):
    Ph_No = request.POST.get('phno')
    Password = request.POST.get('pwd')
    if len(Ph_No)==10:
        res = Users.objects.filter(User_Phno=Ph_No)
        if len(Password)<=10:
            for i in res:
                if i.User_Phno==Ph_No and i.Password==Password:
                    return render(request, 'order1.html')
                else:
                    res1 = 'wrong user'
                    return render(request,'clogin.html',{'res1':res1})
        else:
            res1 = 'Password length must be less than or equals to 10 Characters only'
            return render(request, 'clogin.html', {'res1': res1})
    else:
        res1 = 'Phone Number Must be 10 Characters'
        return render(request,'clogin.html',{'res1':res1})
def showOrder1(request):
    return render(request,'order1.html')
def showSearch(request):
    a = request.POST.get('mname')
    res = Medicine.objects.filter(Med_Name__contains=a)
    # for i in res:
    #     request.session['key'] = i.Medicine_Id
    #     b = request.session['key']
    return render(request,'search.html',{'res':res})
def showOrder2(request):
    return render(request,'order2.html')

def showDifflam(request):
    request.session['key'] = 1306
    res = Medicine.objects.filter(Medicine_Id=1306)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
        return render(request,'difflam.html',{'Mid':Mid,'Cost':Cost})
def showNexium(request):
    request.session['key'] = 1309
    res = Medicine.objects.filter(Medicine_Id=1309)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
        return render(request, 'Nexium.html',{'Mid':Mid,'Cost':Cost})
def showNurofen_Ibuprofen(request):
    request.session['key'] = 1302
    res = Medicine.objects.filter(Medicine_Id=1302)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
        return render(request, 'Nurofen_Ibuprofen.html',{'Mid':Mid,'Cost':Cost})
def showPanadol_Paracetamol(request):
    request.session['key'] = 1303
    res = Medicine.objects.filter(Medicine_Id=1303)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
    return render(request,'Panadol Paracetamol.html',{'Mid':Mid,'Cost':Cost})
def showPanamax(request):
    request.session['key'] = 1310
    res = Medicine.objects.filter(Medicine_Id=1310)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
    return render(request,'Panamax.html',{'Mid':Mid,'Cost':Cost})
def showRobitussin(request):
    request.session['key'] = 1305
    res = Medicine.objects.filter(Medicine_Id=1305)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
    return render(request,'Robitussin.html',{'Mid':Mid,'Cost':Cost})
def showSambucol(request):
    request.session['key'] = 1304
    res = Medicine.objects.filter(Medicine_Id=1304)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
    return render(request,'Sambucol.html',{'Mid':Mid,'Cost':Cost})
def showSavlon_Antiseptic_Cream(request):
    request.session['key'] = 1308
    res = Medicine.objects.filter(Medicine_Id=1308)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
    return render(request,'Savlon Antiseptic Cream.html',{'Mid':Mid,'Cost':Cost})
def showStrepsils(request):
    request.session['key'] = 1301
    res = Medicine.objects.filter(Medicine_Id=1301)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
    return render(request,'Strepsils.html',{'Mid':Mid,'Cost':Cost})
def showVicks_VapoDrops(request):
    request.session['key'] = 1307
    res = Medicine.objects.filter(Medicine_Id=1307)
    for i in res:
        Mid = i.Medicine_Id
        Cost = i.Cost
    return render(request,'Vicks VapoDrops.html',{'Mid':Mid,'Cost':Cost})

def showAddOpr(request):
    return render(request,'AddOperator.html')
def saveOpr_Details(request):
    Id = int(request.POST.get('oid'))
    Name = request.POST.get('oname')
    Password = request.POST.get('pwd')
    C_Password = request.POST.get('cnfpwd')
    if len(Password)<=10 and len(C_Password)<=10:
        if Password == C_Password:
            O_data = Operators(Operator_Id=Id,Opr_Name=Name,Password=Password,Confirm_Password=C_Password)
            O_data.save()
            res = 'Operator Added'
            return render(request,'AddOperator.html',{'res':res})
        else:
            res = 'Password and Confirm Password does not match'
            return render(request,'AddOperator.html',{'res':res})
    else:
        res = 'Password length must be less than or equal to 10 characters only'
        return render(request, 'AddOperator.html', {'res': res})

def showOlogin(request):
    return render(request,'ologin.html')
def showAfter_Login(request):
    Id = int(request.POST.get('oid'))
    Password = request.POST.get('pwd')
    if len(Password)<=10:
        res = Operators.objects.filter(Operator_Id=Id)
        for i in res:
            Id1 = i.Operator_Id
            Pwd = i.Password
            if Id1 == Id and Pwd == Password:
                return render(request,'insert_or_showDetails.html')
            else:
                res1 = 'You enter wrong Operator'
                return render(request, 'ologin.html', {'res1': res1})
    else:
        res1 = 'Password length must be less than or equals to 10 characters only'
        return render(request, 'ologin.html', {'res1': res1})

def showM_Details(request):
    res = Medicine.objects.all()
    return render(request, 'm_Details.html', {'res': res})
def showUpdate(request,id):
    update = Medicine.objects.get(Medicine_Id=id)
    return render(request,'Update.html',{'update':update})
def showUpdate_Rec(request,id):
    a = request.POST.get('mid')
    b = request.POST.get('mname')
    c = request.POST.get('cost')
    d = request.POST.get('ava')
    res = Medicine.objects.get(Medicine_Id=id)
    res.Medicine_Id = a
    res.Med_Name = b
    res.Cost = c
    res.Availability = d
    res.save() 
    return redirect('m_details')

def showDelete(request,id):
    res = Medicine.objects.get(Medicine_Id=id)
    res.delete()
    return redirect('m_details')

def insert_Medicine(request):
    return render(request,'insert_Medicine.html')

def saveMed_Details(request):
    Mid = int(request.POST.get('mid'))
    Mname = request.POST.get('mname')
    Cost = eval(request.POST.get('mcost'))
    Availability = int(request.POST.get('mav'))
    M_data = Medicine(Medicine_Id=Mid,Med_Name=Mname,Cost=Cost,Availability=Availability)
    M_data.save()
    res = 'Medicine Inserted'
    return render(request,'insert_Medicine.html',{'res':res})

def showBuy(request,Mid):
    res = Medicine.objects.filter(Medicine_Id=Mid)
    # request.session['mdata'] = res
    return render(request,'buy.html',{'res':res})

def showBuy2(request):
    cost = eval(request.POST.get('cost'))
    quan = int(request.POST.get('quan'))
    tot_c = cost * quan
    return render(request,'buy2.html',{'tot':tot_c,'cost':cost,'quan':quan})
def showPayment(request):
    q = int(request.POST.get('f_quan'))
    mid = request.session['key']
    res = Medicine.objects.filter(Medicine_Id=mid)
    print(res)
    p = 0
    for i in res:
        print(i.Medicine_Id)
        print(i.Cost)
        print(i.Availability)
        i.Availability = i.Availability - q
        print(i.Availability)
        res.Availability=i.Availability
        p= i.Availability
    print(p)
    res.update(Availability=p)
    return render(request,'payment.html')