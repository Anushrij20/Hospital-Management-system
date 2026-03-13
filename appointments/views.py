from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from .models import Availability, Booking, UserProfile
from django.contrib.auth import authenticate, login, logout
from django.utils import timezone
from .email_service import send_email
from django.contrib.auth.decorators import login_required



def home(request):
    return render(request, "home.html")


@login_required
def book_appointment(request):

    if request.user.userprofile.role != "patient":
        return redirect("/")

    doctors = Availability.objects.filter(date__gte=timezone.now().date())

    if request.method == "POST":

        doctor_id = request.POST.get("doctor")
        appointment_date = request.POST.get("appointment_date")
        appointment_time = request.POST.get("appointment_time")
        patient_name = request.POST.get("patient_name")
        patient_email = request.POST.get("patient_email")

        doctor = Availability.objects.get(id=doctor_id)

        existing = Booking.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time
        ).exists()

        if existing:
            return render(request, "book.html", {
                "doctors": doctors,
                "message": "This slot is already booked"
            })

        Booking.objects.create(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            patient_name=patient_name,
            patient_email=patient_email
        )
        
        send_email(
            patient_email,
            "Appointment Confirmation",
            f"Your appointment with Dr {doctor.doctor_name} on {appointment_date} at {appointment_time} is confirmed."
        )

        # CREATE GOOGLE CALENDAR LINK
        start = f"{appointment_date}T{appointment_time}".replace("-", "").replace(":", "")
        end = start

        calendar_link = (
            "https://calendar.google.com/calendar/render?action=TEMPLATE"
            f"&text=Appointment+with+Dr+{doctor.doctor_name}"
            f"&dates={start}/{end}"
            f"&details=Hospital+Appointment"
        )

        return render(request, "success.html", {
            "calendar_link": calendar_link
        })

    return render(request, "book.html", {"doctors": doctors})

def signup(request):

    if request.method == "POST":

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        UserProfile.objects.create(
            user=user,
            role=role
        )

        login(request,user)

        return redirect('/')

    return render(request,"signup.html")

def user_login(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:

            login(request,user)

            return redirect('/')

    return render(request,"login.html")

def user_logout(request):

    logout(request)

    return redirect('/')


from django.contrib.auth.decorators import login_required
from .models import Availability


@login_required
def doctor_dashboard(request):

    if request.user.userprofile.role != "doctor":
        return redirect("/")

    if request.method == "POST":

        doctor_name = request.user.username
        date = request.POST.get("date")
        start_time = request.POST.get("start_time")
        end_time = request.POST.get("end_time")

        Availability.objects.create(
            doctor_name=doctor_name,
            date=date,
            start_time=start_time,
            end_time=end_time
        )

        return redirect("/doctor/dashboard")

    return render(request,"doctor_dashboard.html")
    