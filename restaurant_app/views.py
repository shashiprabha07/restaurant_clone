from django.shortcuts import render, redirect, get_object_or_404
from .models import Signup, Restaurant, Menu
from .forms import SignupForm, RestaurantForm, MenuForm


# Home Page

def index(request):
    return render(request, 'index.html')

# Signup

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'success.html')
    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})

# Signin

def signin(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = Signup.objects.filter(username=username, password=password)

        if user.exists():
            if username == 'admin':
                return render(request, 'admin_home.html')
            else:
                return render(request, 'customer_home.html')
        else:
             return render(request, 'fail.html')

    return render(request, 'signin.html')

# Add Restaurant

def add_restaurant(request):
    if request.method == 'POST':
        form = RestaurantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('display_restaurants')
    else:
        form = RestaurantForm()

    return render(request, 'add_restaurant.html', {'form': form})

# Display Restaurants

def display_restaurants(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'display_restaurants.html', {'restaurants': restaurants})

# Customer Restaurant View

def show_restaurants(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'show_restaurants.html', {'restaurants': restaurants})

# Update Restaurant

def update_restaurant(request, id):
    restaurant = get_object_or_404(Restaurant, id=id)

    if request.method == 'POST':
        form = RestaurantForm(request.POST, instance=restaurant)
        if form.is_valid():
            form.save()
            return redirect('display_restaurants')
    else:
        form = RestaurantForm(instance=restaurant)

    return render(request, 'update_restaurant.html', {'form': form})

# Delete Restaurant

def delete_restaurant(request, id):
    restaurant = get_object_or_404(Restaurant, id=id)

    if request.method == 'POST':
        restaurant.delete()
        return redirect('display_restaurants')

    return render(request, 'confirm_delete.html', {'restaurant': restaurant})

# Add Menu

def update_menu(request):
    if request.method == 'POST':
        form = MenuForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customer_menu')
    else:
        form = MenuForm()

    return render(request, 'update_menu.html', {'form': form})

# Show Menu

def customer_menu(request):
    menu = Menu.objects.all()
    return render(request, 'customer_menu.html', {'menu': menu})
