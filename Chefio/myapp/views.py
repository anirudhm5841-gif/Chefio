from django.contrib.auth.decorators import login_required
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from myapp.models import *
from django.http import HttpResponse

from django.contrib import auth
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .prediction import predict_food
import pandas as pd
from django.shortcuts import redirect, get_object_or_404



# Create your views here.
def login(request):
    return render(request,'sign_in.html')



def login_post(request):
    username=request.POST['textfield']
    password=request.POST['password']
    ob=login_table.objects.filter(username=username,password=password)
    if ob.exists():
        obb=login_table.objects.get(username=username,password=password)
        request.session['lid']=obb.id
        if obb.type=='admin':
            ob1=auth.authenticate(username='admin',password='admin')
            if ob1 is not None:
                auth.login(request,ob1)
            request.session['lid'] = obb.id
            return HttpResponse('''<script>alert('welcome to admin page');window.location='/admin_page';</script>''')
        elif obb.type=='user':
            ob1 = auth.authenticate(username='admin', password='admin')
            if ob1 is not None:
                auth.login(request, ob1)
            request.session['lid'] = obb.id
            return HttpResponse('''<script>alert('welcome to user page');window.location='/user_page';</script>''')
        else:
            return HttpResponse('''<script>alert('Invalid');window.location='/';</script>''')
    else:
        return HttpResponse('''<script>alert('Invalid');window.location='/';</script>''')


@login_required(login_url='/')
def admin_page(request):
    return render(request,'admin_form/index.html')


@login_required(login_url='/')
def block(request):
    ob=user_table.objects.all()
    return render(request,'admin_form/block.html',{'record':ob})


@login_required(login_url='/')
def block_user(request,id):
    request.session['uid']=id
    ob=login_table.objects.get(id=id)
    ob.type='block'
    ob.save()
    return HttpResponse('''<script>alert('user blocked');window.location='/block';</script>''')


@login_required(login_url='/')
def unblock_user(request, id):
    request.session['uid'] = id
    ob = login_table.objects.get(id=id)
    ob.type = 'user'
    ob.save()
    return HttpResponse('''<script>alert('user unblocked');window.location='/block';</script>''')


@login_required(login_url='/')
def view_app_rate(request):
    ob = app_rating_table.objects.all()
    return render(request,'admin_form/view_app_rate.html',{'record':ob})


@login_required(login_url='/')
def add_app_rating(request):
    return render(request,'user_form/add_app_rating.html')


@login_required(login_url='/')
def add_app_rating_post(request):
    rating=request.POST['rating']
    review=request.POST['review']

    ob=app_rating_table()
    ob.rating=rating
    ob.review=review
    ob.reply='pending'
    import datetime
    ob.date=datetime.datetime.now()
    ob.USER_ID = user_table.objects.get(LOGIN_ID_id=request.session['lid'])
    ob.save()
    return HttpResponse('''<script>alert('rating added successfully');window.location='/add_app_rating';</script>''')




def reg_page(request):
    return render(request,'sign_in.html')



def reg_page_post(request):
    print("registration post called")
    print("registration post called")
    name = request.POST['textfield']
    phone = request.POST['textfield2']
    email = request.POST['textfield3'] 
    address = request.POST['textfield4']
    place = request.POST['textfield5']
    image = request.FILES['fileField']
    fs = FileSystemStorage()
    fp = fs.save(image.name, image)
    username = request.POST['textfield6']
    password = request.POST['textfield7']
    confirm_password = request.POST['textfield9']  # ✅ corrected

    # ✅ Check if passwords match
    if password != confirm_password:
        return HttpResponse("<script>alert('Passwords do not match');window.history.back();</script>")

    # ✅ Save login info
    ob = login_table()
    ob.username = username
    ob.password = password
    ob.type = 'user'
    ob.save()

    # ✅ Save user info
    obb = user_table()
    obb.name = name
    obb.phone = phone
    obb.email = email
    obb.address = address
    obb.place = place
    obb.image = fp
    obb.LOGIN_ID = ob
    obb.save()

    return HttpResponse("<script>alert('Registration successful');window.location='/';</script>")






#exact function to handle upload dish and prediction
@login_required(login_url='/')
def upload_dish(request):

    #helper function to handle NaN values
    def safe(val):
        return "" if pd.isna(val) else val
    
    if request.method == "POST":
        print("Upload dish POST called")
        img = request.FILES.get('fileField')
        print("Uploaded image:", img)
        # saving the uploaded image temporarily
        img_name = img.name
        fs = FileSystemStorage()
        img_path = fs.save(img_name, img)
        img_full_path = fs.path(img_path)
        print("Image saved at:", img_full_path)

        if not img:
            return render(request, 'user_form/upload_dish.html', {
                'error': 'Please upload an image'
            })

        # 🔮 Predict food
        print("Calling predict_food function")
        #image path is passed to the predict_food function
        recipe, predicted_food = predict_food(img_full_path)
        image_render_path = 'media/' + img_name  # Path to be used in template rendering
        return render(request, 'user_form/view_result.html', {
    'food_name': predicted_food,
    'ingredients': safe(recipe['ingredients']),
    'steps': safe(recipe['instructions']),
    'description': safe(recipe['description']), #shown if descrption is present in csv
    'image_path': image_render_path,  # Path to the uploaded image
    })

    return render(request, 'user_form/upload_dish.html')


@login_required(login_url='/')
def dish_upload(request):
    return render(request,'user_form/dish_upload.html')
#databse save function for uploaded dish
@login_required(login_url='/')
def dish_upload_post(request):
    dish_name=request.POST['textfield']
    ingredients=request.POST['textarea']
    instruction=request.POST['textarea2']
    description=request.POST['textarea3']
    image=request.FILES['fileField']
    category = request.POST['category']
    cuisine = request.POST['cuisine']
    video_link=request.POST['textfield5']
    fs = FileSystemStorage()
    fp = fs.save(image.name, image)
    ob=dish_table()
    ob.dish_name=dish_name
    ob.ingredients=ingredients
    ob.instruction=instruction
    ob.description=description
    ob.category = category
    ob.cuisine = cuisine
    ob.image=fp
    ob.video_link=video_link
    ob.USER_ID=user_table.objects.get(LOGIN_ID_id=request.session['lid'])
    ob.save()
    return HttpResponse(("<script>alert('dish uploaded successful');window.location='/dish_upload';</script>"))

from django.db.models import Avg

@login_required(login_url='/')
def view_dish(request):
    ob=dish_table.objects.annotate(avg_rating=Avg('dish_rating_table__rating')).all()
    return render(request,'user_form/view_dish.html',{'record':ob})

@login_required(login_url='/')
def user_page(request):
    return render(request,'user_form/index2.html')



@login_required(login_url='/')
def view_app_rate_user(request):
    ob=app_rating_table.objects.all()
    return render(request,'user_form/view_app_rate_user.html',{'record':ob})


@login_required(login_url='/')
def view_result(request):
    ob=dish_table.objects.all()
    return render(request,'user_form/view_result.html',{'record':ob})


@login_required(login_url='/')
def manage_user(request):
    ob = user_table.objects.get(LOGIN_ID_id=request.session['lid'])
    obb = dish_table.objects.filter(USER_ID__LOGIN_ID_id=request.session['lid'])
    return render(request,'user_form/manage_user.html',{'record':ob,'dishes':obb})



@login_required(login_url='/')
def edit_user(request,id):
    request.session['uid']=id
    ob=user_table.objects.get(id=id)
    return render(request,'user_form/edit_user.html',{'record':ob})



@login_required(login_url='/')
def edit_user_post(request):
    name=request.POST['textfield']
    phone=request.POST['textfield2']
    email=request.POST['textfield3']
    image=request.FILES['file']
    address=request.POST['textfield4']
    place=request.POST['textfield5']

    if 'file' in request.FILES:
        fs = FileSystemStorage()
        fp = fs.save(image.name, image)

        obb = user_table.objects.get(id=request.session['uid'])
        obb.name = name
        obb.phone = phone
        obb.email = email
        obb.image = fp
        obb.address = address
        obb.place = place
        obb.save()
        return HttpResponse('''<script>alert('profile edited successfully');window.location='/manage_user';</script>''')

    else:

        obb = user_table.objects.get(id=request.session['uid'])
        obb.name = name
        obb.phone = phone
        obb.email = email
        obb.address = address
        obb.place = place
        obb.save()
        return HttpResponse('''<script>alert('profile edited successfully');window.location='/user_page';</script>''')



@login_required(login_url='/')
def reply(request,id):
    request.session['rid']=id
    ob=app_rating_table.objects.get(id=id)
    return render(request,'admin_form/reply.html')



@login_required(login_url='/')
def reply_post(request):
    reply=request.POST['textfield']
    ob=app_rating_table.objects.get(id=request.session['rid'])
    ob.reply=reply
    ob.save()
    return HttpResponse('''<script>alert('reply send successfully');window.location='/view_app_rate';</script>''')



@login_required(login_url='/')
def logout(request):
    return render(request,'sign_in.html')


def admin_logout(request):
    auth.logout(request)
    return render(request,'sign_in.html')


def user_logout(request):
    auth.logout(request)
    return render(request,'sign_in.html')

from .models import dish_table,login_table

# Admin – View & Manage Dishes
def admin_manage_dishes(request):
    if 'lid' not in request.session:
        request.session['uid'] = id

    record = dish_table.objects.all().order_by('-id')

    return render(request, 'admin_form/admin_manage_dishes.html', {'record': record})



def delete_dish(request, id):
    if 'lid' not in request.session:
        return redirect('login')   # ✅ FIXED

    login = login_table.objects.get(id=request.session['lid'])
    if login.type != 'admin':
        return redirect('login')   # ✅ FIXED

    dish = get_object_or_404(dish_table, id=id)
    dish.delete()

    return redirect('admin_manage_dishes')







@login_required(login_url='/')
def view_single_recipe(request, id):
    dish = get_object_or_404(dish_table, id=id)
    reviews = dish_rating_table.objects.filter(DISH_ID=dish).order_by('-date')
    return render(request, 'user_form/single_recipe.html', {'dish': dish, 'reviews': reviews})


@login_required(login_url='/')
def add_dish_rating(request):
    if request.method == "POST":
        dish_id = request.POST['dish_id']
        rating = request.POST['rating']
        review = request.POST['review']
        
        dish = get_object_or_404(dish_table, id=dish_id)
        user = user_table.objects.get(LOGIN_ID_id=request.session['lid'])
        
        # Create new rating
        rate = dish_rating_table()
        rate.DISH_ID = dish
        rate.USER_ID = user
        rate.rating = rating
        rate.review = review
        import datetime
        rate.date = datetime.date.today()
        rate.save()
        
        return HttpResponse(f"<script>alert('Rating submitted successfully');window.location='/view_single_recipe/{dish_id}/';</script>")


@login_required(login_url='/')
def view_dish_ratings(request, id):
    dish = get_object_or_404(dish_table, id=id)
    reviews = dish_rating_table.objects.filter(DISH_ID=dish).order_by('-date')
    return render(request, 'user_form/dish_ratings.html', {'dish': dish, 'reviews': reviews})


@login_required(login_url='/')
def reply_dish_rating(request):
    if request.method == "POST":
        rating_id = request.POST['rating_id']
        reply_text = request.POST['reply']
        
        rating = get_object_or_404(dish_rating_table, id=rating_id)
        
        # Security check: Ensure replier owns the dish
        if rating.DISH_ID.USER_ID.LOGIN_ID.id != request.session['lid']:
             return HttpResponse("<script>alert('Unauthorized');window.history.back();</script>")

        rating.reply = reply_text
        rating.save()
        
        return HttpResponse(f"<script>alert('Reply posted');window.location='/view_dish_ratings/{rating.DISH_ID.id}/';</script>")
    return redirect('manage_user')

