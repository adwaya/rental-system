from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from .models import Property, Message, Review, Booking, Favorite
from django.http import JsonResponse
from django.db import models
from .models import VisitBooking
from django.conf import settings
from django.core.mail import send_mail
import razorpay

def home(request):
    return render(request, 'home.html')
def home_api(request):

    properties = Property.objects.all()

    data = []

    for p in properties:
        data.append({
            "title": p.title,
            "location": p.location,
            "price": p.price,
        })

    return JsonResponse(data, safe=False)


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def signup_view(request):

    if request.method == "POST":

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        user.save()
        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'signup.html')


def property_list(request):

    properties = Property.objects.all()

    return render(request, 'property_list.html', {
        'properties': properties
    })

@login_required
def add_property(request):

    if request.method == "POST":
        title = request.POST['title']
        location = request.POST['location']
        price = request.POST['price']
        description = request.POST['description']
        image = request.FILES['image']

        Property.objects.create(
            title=title,
            location=location,
            price=price,
            description=description,
            image=image
        )

        return redirect('properties')

    return render(request, 'add_property.html')


def search_property(request):

    query = request.GET.get('location')

    properties = Property.objects.filter(location__icontains=query)

    return render(request, 'property_list.html', {
        'properties': properties
    })


def chat(request):

    messages = Message.objects.all()

    return render(request,'chat.html',{'messages':messages})


def book_property(request, property_id):

    property = Property.objects.get(id=property_id)

    if request.method == "POST":

        check_in = request.POST['check_in']
        check_out = request.POST['check_out']

        Booking.objects.create(
            user=request.user,
            property=property,
            check_in=check_in,
            check_out=check_out
        )
        send_mail(

    'StayHaven Booking Confirmation',

    'Your property booking was successful.',

    settings.EMAIL_HOST_USER,

    [request.user.email],

    fail_silently=False,
)

        return redirect('properties')

    return render(request,'booking.html',{'property':property})


def add_review(request, property_id):

    property = Property.objects.get(id=property_id)

    if request.method == "POST":

        rating = request.POST['rating']
        comment = request.POST['comment']

        Review.objects.create(
            user=request.user,
            property=property,
            rating=rating,
            comment=comment
        )

        return redirect('properties')

    return render(request, 'review.html', {'property': property})


def map_view(request):

    properties = Property.objects.all()

    return render(request,'map.html',{'properties':properties})


def add_favorite(request, property_id):

    property = Property.objects.get(id=property_id)

    Favorite.objects.create(
        user=request.user,
        property=property
    )

    return redirect('properties')


def recommend_properties(request, property_id):

    property = Property.objects.get(id=property_id)

    recommended = Property.objects.filter(
        location__icontains=property.location
    ).exclude(id=property.id)[:5]

    return render(request, 'recommendations.html', {
        'recommended': recommended
    })

    from django.http import JsonResponse
from .models import Property

def property_api(request):

    properties = Property.objects.all()

    data = []

    for p in properties:

        data.append({
            "id": p.id,
            "title": p.title,
            "location": p.location,
            "price": p.price
        })

    return JsonResponse(data, safe=False)

    from django.shortcuts import render, get_object_or_404
from .models import Property, Review

def property_detail(request, property_id):

    property = get_object_or_404(Property, id=property_id)
    property.views += 1
    property.save()

    reviews = Review.objects.filter(property=property)

    recommended_properties = Property.objects.filter(
        location=property.location
    ).exclude(id=property.id)[:4]

    context = {
        "property": property,
        "reviews": reviews,
        "recommended_properties": recommended_properties
    }

    return render(request, "property_detail.html", context)
    render(request, "property_detail.html", context)

def contact_owner(request, owner_id):

    owner = User.objects.get(id=owner_id)

    return render(request, 'contact_owner.html', {'owner': owner})


def property_list(request):

    properties = Property.objects.filter(is_approved=True)

    return render(request,'property_list.html',{'properties':properties})

def chat_view(request, user_id):

    receiver = User.objects.get(id=user_id)

    messages = Message.objects.filter(
        sender__in=[request.user, receiver],
        receiver__in=[request.user, receiver]
    ).order_by('created_at')

    if request.method == "POST":

        text = request.POST['message']

        Message.objects.create(
            sender=request.user,
            receiver=receiver,
            text=text
        )

        return redirect('chat', user_id=user_id)

    return render(request,'chat.html',{
        'messages':messages,
        'receiver':receiver
    })

import json
from django.http import JsonResponse
from .models import Property

def chatbot(request):

    data = json.loads(request.body)
    message = data.get("message").lower()

     # Location recommendation
    if "tiruppur" in message:

        houses = Property.objects.filter(location__icontains="tiruppur")[:3]

        if houses:
            reply = "Here are some houses in tiruppur:\n"
            for house in houses:
                reply += f"{house.title} - ₹{house.price}\n"
        else:
            reply = "No houses found in " + message + "."

    elif "coimbatore" in message:

        houses = Property.objects.filter(location__icontains="coimbatore")[:3]

        if houses:
            reply = "Here are houses in Coimbatore:\n"
            for house in houses:
                reply += f"{house.title} - ₹{house.price}\n"
        else:
            reply = "No houses found."

    elif "hello" in message:
        reply = "Hello! I can help you find rental houses."

    elif "price" in message:
        reply = "You can filter houses by price in the search section."
    
    else:
        reply = "Please ask about houses like 'houses in Chennai'."

    return JsonResponse({"reply": reply}) 

@staff_member_required
def approve_property(request, property_id):

    property = Property.objects.get(id=property_id)

    property.is_approved = True
    property.save()

    return redirect('admin_properties')   

    from django.contrib.auth.decorators import login_required
from .models import Property, VisitBooking, Message

@login_required(login_url='/login/')
def owner_dashboard(request):

    properties = Property.objects.filter(owner=request.user)

    bookings = VisitBooking.objects.filter(property__owner=request.user)

    messages = Message.objects.filter(receiver=request.user)

    context = {
        'properties': properties,
        'bookings': bookings,
        'messages': messages
    }

    return render(request, 'owner_dashboard.html', context)

from django.contrib.admin.views.decorators import staff_member_required
from .models import Property

@staff_member_required
def admin_properties(request):

    properties = Property.objects.filter(is_approved=False)

    return render(request, 'admin_properties.html', {'properties': properties})

def search_property(request):

    location = request.GET.get('location')

    properties = Property.objects.filter(location__icontains=location)

    return render(request,"property_list.html",{"properties":properties})

from django.contrib.auth.models import User

def admin_dashboard(request):

    total_users = User.objects.count()

    total_properties = Property.objects.count()

    total_bookings = Booking.objects.count()

    total_revenue = 0
    # Filter bookings to only count completed/confirmed ones
    confirmed_bookings = bookings.filter(status='confirmed')
    bookings = Booking.objects.all()

    for b in bookings:

        total_revenue += b.property.price
         # Chart data
    chart_labels = ['Users', 'Properties', 'Bookings']

    chart_data = [
        total_users,
        total_properties,
        total_bookings
    ]

    context = {
        'total_users': total_users,
        'total_properties': total_properties,
        'total_bookings': total_bookings,
        'total_revenue': total_revenue
    }

    return render(request, 'admin_dashboard.html', context)

    from .models import Favorite, Property

def add_favorite(request, property_id):

    property = Property.objects.get(id=property_id)

    Favorite.objects.create(
        user=request.user,
        property=property
    )

    return redirect('property_list')

def nearby_properties(request):

    lat = float(request.GET.get('lat'))
    lng = float(request.GET.get('lng'))

    properties = Property.objects.all()

    data = []

    for p in properties:
        data.append({
            "title": p.title,
            "lat": p.latitude,
            "lng": p.longitude,
            "price": p.price
        })

    return JsonResponse({"properties": data})

from .models import Favorite, Property
from django.shortcuts import redirect

def add_favorite(request, property_id):

    property = Property.objects.get(id=property_id)

    Favorite.objects.create(
        user=request.user,
        property=property
    )

    return redirect('properties')

from django.contrib.auth.decorators import login_required

@login_required(login_url='/login/')
def favorite_list(request):

    favorites = Favorite.objects.filter(user=request.user)

    return render(request, 'favorite.html', {
        'favorites': favorites
    })

from .models import Review

def add_review(request, property_id):

    property = Property.objects.get(id=property_id)

    if request.method == 'POST':

        rating = request.POST['rating']
        comment = request.POST['comment']

        Review.objects.create(
            property=property,
            user=request.user,
            rating=rating,
            comment=comment
        )

        return redirect('property_detail', property_id=property.id)

    return render(request, 'review.html', {
        'property': property
    })

def payment(request, property_id):
    """
    Handle payment initiation for a property rental.
    This view function creates a Razorpay order for a given property and renders
    the payment page with the necessary order and API details.
    Args:
        request (HttpRequest): The HTTP request object containing user session data.
        property_id (int): The unique identifier of the property for which payment is being initiated.
    Returns:
        HttpResponse: Renders 'payment.html' template with context containing:
            - property (Property): The property object for which payment is being made.
            - order_id (str): The Razorpay order ID generated for this transaction.
            - razorpay_key (str): The Razorpay API key for frontend integration.
            - amount (int): The payment amount in paise (currency subunits).
    Raises:
        Property.DoesNotExist: If the property with the given property_id does not exist.
    Note:
        - Requires RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET to be configured in Django settings.
        - The amount is converted to paise (multiplied by 100) as required by Razorpay.
        - Payment capture is enabled (payment_capture=1) for immediate payment confirmation.
    """

    property = Property.objects.get(id=property_id)

    client = razorpay.Client(auth=(
        settings.RAZORPAY_KEY_ID,
        settings.RAZORPAY_KEY_SECRET
    ))

    payment_data = {
        "amount": int(property.price) * 100,
        "currency": "INR",
        "payment_capture": 1
    }

    order = client.order.create(data=payment_data)

    context = {
        'property': property,
        'order_id': order['id'],
        'razorpay_key': settings.RAZORPAY_KEY_ID,
        'amount': payment_data['amount']
    }

    return render(request, 'payment.html', context)

    from django.core.mail import send_mail
from django.conf import settings

    