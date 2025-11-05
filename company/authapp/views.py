from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .models import *
from .forms import *
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

# openai.api_key = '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'
# Create your views here.
def Home(request):
    return render(request,"index.html")

@never_cache
def signup(request):
    if request.method=="POST":
        username=request.POST.get('username')
        email=request.POST.get('email')
        phonenumber=request.POST.get('usernumber')
        pass1=request.POST.get('pass1')
        pass2=request.POST.get('pass2')
        if pass1 !=pass2:
            messages.info(request,"Password is not matching")
            return render(request,"signup.html")
        if len(phonenumber)>10 or len(phonenumber)<10:
            messages.info(request,"Phone number must be 10 digit")
            return render(request,"signup.html")
        try:
            if User.objects.get(username=username):
                messages.warning(request,"UserName is Taken")
                return render(request,"signup.html")
        except Exception as identifier:
            pass
        try:
            if User.objects.get(email=email):
                messages.warning(request,"Email is Taken")
                return render(request,"signup.html")
        except Exception as identifier:
            pass
        myuser = User.objects.create_user(username=username, email=email, password=pass1)

        myuser.save()
        messages.success(request,"User is Created Please Login")
        return render(request,"handlelogin.html")

        
    return render(request,"signup.html")

@never_cache
def handlelogin(request):
    if request.method=="POST":
        username=request.POST.get('username')
        pass1=request.POST.get('pass1')
        myuser=authenticate(username=username,password=pass1)
        if myuser is not None:
            login(request,myuser)
            messages.success(request,"Login Successfull")
            return redirect('/')
        else:
            messages.error(request,"Invalid Credentials")
            return render(request,"handlelogin.html")
    return render(request,"handlelogin.html")

@never_cache
def handlelogout(request):
    logout(request)
    messages.success(request,"Logout Success")
    return redirect('/')

def contact(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        number=request.POST.get('num')
        desc=request.POST.get('desc')
        myquery=Contact(name=name,email=email,phonenumber=number,description=desc)
        myquery.save()

        messages.info(request,"Thanks for Contacting us we will get back soon")
        return redirect('/')
    return render(request,"contact.html")



def enroll(request):
    if not request.user.is_authenticated:
        messages.warning(request, "Please log in to enroll.")
        return redirect('login')  # or your login route name

    # Check if the user already enrolled
    already_enrolled = Enrollment.objects.filter(user=request.user).exists()
    if already_enrolled:
        messages.warning(request, "You have already enrolled.")
        return redirect('profile')  # redirect to profile instead of home

    Membership = MembershipPlan.objects.all()
    SelectTrainer = Trainer.objects.all()
    context = {"Membership": Membership, "SelectTrainer": SelectTrainer}

    if request.method == "POST":
        Fullname = request.POST.get('Fullname')
        email = request.POST.get('email')
        gender = request.POST.get('gender')
        Phonenumber = request.POST.get('Phonenumber')
        DOB = request.POST.get('DOB')
        member = request.POST.get('member')
        trainer = request.POST.get('trainer')
        reference = request.POST.get('reference')
        address = request.POST.get('address')
        if len(Phonenumber)>10 or len(Phonenumber)<10:
            messages.info(request,"Phone number must be 10 digit")
            return render(request,"enroll.html")

        # Get plan object and price
        plan_obj = MembershipPlan.objects.filter(plan=member).first()
        price = plan_obj.price if plan_obj else 0

        # Save enrollment with user reference
        enrollment = Enrollment.objects.create(
            user=request.user,
            Fullname=Fullname,
            Email=email,
            Gender=gender,
            Phonenumber=Phonenumber,
            DOB=DOB,
            SelectMembershipplan=member,
            SelectTrainer=trainer,
            Reference=reference,
            Address=address,
            price=price,
            paymentstatus="Pending"
        )

        # Store in session for payment
        request.session['payment_data'] = {
            "fullname": Fullname,
            "email": email,
            "plan": member,
            "price": price,
            "enrollment_id": enrollment.id
        }

        # Redirect to payment page
        return redirect('payment')

    # Only return context for GET request
    return render(request, "enroll.html", context)


def profile(request):
    if not request.user.is_authenticated:
        return redirect('login')  # redirect if not logged in

    # Fetch enrollment(s) linked to the logged-in user
    enrollments = Enrollment.objects.filter(user=request.user)

    context = {
        "enrollments": enrollments
    }
    return render(request, "profile.html", context)


@login_required
def add_enrollment(request):
    user_email = request.user.email.strip().lower()
    if Enrollment.objects.filter(Email__iexact=user_email).exists():
        messages.warning(request, "You have already enrolled.")
        return redirect('profile')

    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            enrollment = form.save(commit=False)
            enrollment.Email = user_email  # attach current user’s email
            enrollment.save()
            messages.success(request, "Enrollment successful.")
            return redirect('profile')
    else:
        form = EnrollmentForm()
    return render(request, 'enroll_form.html', {'form': form, 'action': 'Add'})

# Edit enrollment
@login_required
def edit_enrollment(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk, Email__iexact=request.user.email)

    if request.method == 'POST':
        form = EnrollmentForm(request.POST, instance=enrollment, is_edit=True)
        if form.is_valid():
            form.save()
            messages.success(request, "Enrollment updated.")
            return redirect('profile')
    else:
        form = EnrollmentForm(instance=enrollment, is_edit=True)
    
    return render(request, 'enroll_form.html', {'form': form, 'action': 'Edit'})


# Delete enrollment
@login_required
def delete_enrollment(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk, Email__iexact=request.user.email)
    enrollment.delete()
    messages.success(request, "Enrollment deleted.")
    return redirect('profile')

@csrf_exempt
def chatbot_reply(request):
    if request.method == 'POST':
        user_message = request.POST.get('message', '').lower()

        if "membership" in user_message:
            bot_reply = "We offer Basic, Premium, and Family plans starting at INR 2000/month."
        elif "hours" in user_message or "open" in user_message:
            bot_reply = "We're open from 6 AM to 10 PM every day!"
        elif "location" in user_message:
            bot_reply = "We're located at 123 Main Street, Downtown."
        elif "thanks" in user_message or "thank you" in user_message:
            bot_reply = "You are Welcome!."
        else:
            bot_reply = "I'm not sure, but I can connect you with a human trainer!"

        return JsonResponse({'reply': bot_reply})

    return JsonResponse({'error': 'Invalid request'}, status=400)

def gallery(request):
    posts=Gallery.objects.all()
    context={"posts":posts}
    return render(request,"gallery.html",context)

def about(request):
    return render(request,"about.html")


def payment_page(request):
    # Retrieve payment data from the session
    payment_data = request.session.get('payment_data')

    # If no payment data, redirect back to enrollment page
    if not payment_data:
        return redirect('enroll')

    return render(request, "payment.html", {"payment_data": payment_data})


def payment_success(request):
    # Safely check for payment data in the session
    payment_data = request.session.get('payment_data')

    if payment_data:
        user = payment_data.get('fullname', 'User')
        messages.success(request, f"Payment successful! Welcome, {user} 🎉")
        # Remove payment data after success
        del request.session['payment_data']
    else:
        messages.info(request, "No payment session found. Please complete payment again.")
        return redirect('payment_page')

    return render(request, "payment_success.html")


def payment_confirmation(request):
    # Show a simple confirmation message or page
    return render(request, 'payment_confirmation.html')

def services(request):
    return render(request,"services.html")

def subscribe(request):
    if request.method == "POST":
        email=request.POST.get('email')
        messages.success(request,"Thank you for subscribing to our fitness website")
        return redirect(request.META.get('HTTP_REFERER','/'))

