from django.shortcuts import render
from geopy.distance import geodesic
from .models import Mechanic
import requests
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.core.mail import send_mail
from django.conf import settings

def home(request):
    return render(request, 'mechanics/home.html')

def find_mechanics(request):
    if request.method == 'POST':
        specialization = request.POST.get('specialization')
        other_problem = request.POST.get('other_problem', '')
        use_auto = request.POST.get('use_auto')

        # If "Other" was selected, use the custom problem text
        if specialization == 'Other' and other_problem:
            specialization = other_problem

        user_lat = None
        user_lon = None

        # Handle location
        if use_auto == 'true':
            try:
                user_lat = float(request.POST.get('latitude'))
                user_lon = float(request.POST.get('longitude'))
            except (TypeError, ValueError):
                return render(request, 'mechanics/home.html', {'error': 'Invalid coordinates'})
        else:
            location_name = request.POST.get('manual_location')
            try:
                response = requests.get(
                    f"https://nominatim.openstreetmap.org/search?format=json&q={location_name}",
                    headers={'User-Agent': 'mechanic-locator-app'}
                )
                response.raise_for_status()  # raise error for HTTP problems
                data = response.json()
                if data:
                    user_lat = float(data[0]['lat'])
                    user_lon = float(data[0]['lon'])
                else:
                    return render(request, 'mechanics/home.html', {'error': 'Location not found'})
            except requests.exceptions.RequestException as e:
                return render(request, 'mechanics/home.html', {'error': f'Error fetching location: {e}'})
            except ValueError:
                return render(request, 'mechanics/home.html', {'error': 'Invalid response from location service'})

        # If lat/lon still not set
        if not user_lat or not user_lon:
            return render(request, 'mechanics/home.html', {'error': 'Could not detect your location'})

        user_location = (user_lat, user_lon)
        mechanics = Mechanic.objects.filter(available=True)

        results = []
        for mechanic in mechanics:
            mechanic_location = (mechanic.latitude, mechanic.longitude)
            distance = geodesic(user_location, mechanic_location).km
            if specialization.lower() in mechanic.specialization.lower():
                results.append({
                    'name': mechanic.name,
                    'specialization': mechanic.specialization,
                    'distance': round(distance, 2),
                    'phone': mechanic.phone
                })

        results = sorted(results, key=lambda x: x['distance'])
        return render(request, 'mechanics/results.html', {'results': results})

    return render(request, 'mechanics/home.html')

from django.shortcuts import render

def index(request):
    return render(request, 'mechanics/index.html')

def about(request):
    return render(request, 'mechanics/about.html')

def booking(request):
    return render(request, 'mechanics/booking.html')

def contact(request):
    return render(request, 'mechanics/contact.html')

def service(request):
    return render(request, 'mechanics/service.html')

def team(request):
    return render(request, 'mechanics/team.html')

def testimonial(request):
    return render(request, 'mechanics/testimonial.html')

def error_404(request):
    return render(request, 'mechanics/404.html')




# Register View
def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm = request.POST['confirm']

        if password != confirm:
            messages.error(request, "Passwords do not match!")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists!")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully! Please log in.")
        return redirect('login')
    return render(request, 'mechanics/register.html')


# Login View
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome {user.username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'mechanics/login.html')


# Logout View
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


# # Forgot Password View
# def forgot_password_view(request):
#     if request.method == "POST":
#         email = request.POST['email']
#         try:
#             user = User.objects.get(email=email)
#             reset_link = "https://example.com/reset"  # Placeholder for now
#             send_mail(
#                 "Password Reset Request",
#                 f"Hi {user.username},\n\nClick the link below to reset your password:\n{reset_link}\n\nIf you didn’t request this, ignore this email.",
#                 settings.DEFAULT_FROM_EMAIL,
#                 [email],
#                 fail_silently=False,
#             )
#             messages.success(request, "Password reset instructions have been sent to your email.")
#         except User.DoesNotExist:
#             messages.error(request, "Email not found!")
#     return render(request, 'mechanics/forgot_password.html')

from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.models import User
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.shortcuts import render, redirect
from django.urls import reverse

def forgot_password_view(request):
    if request.method == "POST":
        email = request.POST['email']
        try:
            user = User.objects.get(email=email)

            # Generate unique token and uid
            token = default_token_generator.make_token(user)
            uid = urlsafe_base64_encode(force_bytes(user.pk))

            # Build the reset link dynamically
            reset_link = request.build_absolute_uri(
                reverse('reset_password_confirm', kwargs={'uidb64': uid, 'token': token})
            )

            # Send the real email
            send_mail(
                subject="Password Reset Request",
                message=(
                    f"Hi {user.username},\n\n"
                    f"Click the link below to reset your password:\n{reset_link}\n\n"
                    f"If you didn’t request this, ignore this email."
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )

            messages.success(request, "Password reset instructions have been sent to your email.")
            return redirect('forgot_password')

        except User.DoesNotExist:
            messages.error(request, "Email not found!")

    return render(request, 'mechanics/forgot_password.html')




from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    from django.contrib import messages
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')


