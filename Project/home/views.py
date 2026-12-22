from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.views.decorators.csrf import csrf_exempt
import pymongo
from django.conf import settings
from .forms import AdminForm, LoginForm, SignForm, CardForm, TransactionForm
from .fraud_check import is_suspicious
import random
import string

client = pymongo.MongoClient(settings.DB_NAME)
db = client['Bank']
users = db["Users"]

# Create your views here.

@csrf_exempt
def dashboard(request):
    user_data = users.find({'email':request.session['email']})
    return render(request, 'dashboard.html',{'user_data':user_data})


@csrf_exempt
def admin(request):
    if request.method=="POST":
        form = AdminForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get("email")
            user = users.find_one({'email':email})
            # Without payments there is nothing to check, so the status stays "unknown"
            if user and user["transactions"]:
                if is_suspicious(user["transactions"]):
                    status = "suspicious behaviour"
                else:
                    status = "normal behaviour"
                users.update_one({'email':email}, {'$set': {'status':status}})

    all_users = users.find({})
    return render(request, 'vysh.html',{'all_users':all_users})


@csrf_exempt
def transaction(request):
    if request.method=="POST":
        form = TransactionForm(request.POST)
        if form.is_valid():
            users.update_one({'email':request.session['email']},
            { '$push': { 'transactions': 
            {"TX_DATETIME" : str(form.cleaned_data.get("date"))[:19],
            "TX_AMOUNT": form.cleaned_data.get("amount")}} })
            return HttpResponseRedirect('http://127.0.0.1:8000/home/dashboard/')
    else:
        form = TransactionForm() 
    return render(request, 'checkout.html',{})

@csrf_exempt
def reg_card(request):
    if request.method=="POST":
        form = CardForm(request.POST)
        for field in form:
                print("Field Error:", field.name,  field.errors)
        if form.is_valid():
            cardnum = ''.join(random.choice(string.digits) for _ in range(16))
            cvv = ''.join(random.choice(string.digits) for _ in range(3))
            update_data = users.update_one({'email':request.session['email']}, {'$set':
            {'adr':"null",
            'card_no':cardnum,
            'cv':cvv,
            'exp_date': '12/26',
            'phone':form.cleaned_data.get("phone"),
            'aadhar':form.cleaned_data.get("aadhar"),
            'nationality':form.cleaned_data.get("nation"),
            'dob':form.cleaned_data.get("date")}})

            print(update_data)
            return HttpResponseRedirect('http://127.0.0.1:8000/home/dashboard/')
    else:
        form = CardForm() 

    return render(request, 'creditcard_regis.html',{})


@csrf_exempt
def login(request):
    if request.method=="POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data.get("your_name"))
            print(form.cleaned_data.get("your_pass"))
            if(form.cleaned_data.get("your_name")!="admin" and form.cleaned_data.get("your_pass")!="admin"):
                request.session['email'] = form.cleaned_data.get("your_name")
                details = users.find({'email':form.cleaned_data.get("your_name")})
                for r in details:
                    if(r["pwd"]==form.cleaned_data.get("your_pass")):
                        print("Login Successful!")
                        return HttpResponseRedirect('http://127.0.0.1:8000/home/dashboard/')
            else:
                request.session['email'] = form.cleaned_data.get("your_name")
                return HttpResponseRedirect('http://127.0.0.1:8000/home/admin/')
    else:
        form = LoginForm() 

    return render(request, 'sign-in.html',{})

@csrf_exempt
def register(request):
    if request.method=="POST":
        form = SignForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            if(form.cleaned_data.get("fpass") == form.cleaned_data.get("re_pass")):
                x = users.find({'email':form.cleaned_data.get("email")})
                if(len(list(x))==0):
                    print("OK")
                    request.session['email'] = form.cleaned_data.get("email")
                    print(form.cleaned_data.get("name"))
                    print(form.cleaned_data.get("email"))
                    print(form.cleaned_data.get("fpass"))

                    data = {
                        "name": form.cleaned_data.get("name"),
                        "status":"unknown",
                        "email" : form.cleaned_data.get("email"),
                        "pwd" : form.cleaned_data.get("fpass"),
                        "transactions":[],
                        "card_no" : "Click Register Card to update these details",
                        "exp_date" : "Click Register Card to update these details",
                        "cv":"Click Register Card to update these details",
                        "add":"Click Register Card to update these details",
                        "aadhar":"Click Register Card to update these details",
                        "phone":"Click Register Card to update these details",
                        "nationality":"Click Register Card to update these details",
                        "dob":""
                    }
                    print(data)
                    users.insert_many([data])
                    return HttpResponseRedirect('http://127.0.0.1:8000/home/login/')
                else:
                    form = SignForm() 
    else:
        print("NOT VALID")
        form = SignForm() 
    return render(request, 'index.html',{})