from django.shortcuts import render,reverse
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate,login as auth_login ,logout as auth_logout
from django.contrib.auth.decorators import login_required
from user.models import *
from customers.models import *
from companies.models import *
from customers.forms import *
from main.function import generate_form_errors
from django.shortcuts import get_object_or_404

from django.core.paginator import Paginator
from companies.forms import JobApplicationForm
from django.contrib import messages



@login_required(login_url="/login/")
def index(request):
    user = request.user
    customer = Customer.objects.get(user=user)
    categories = Category.objects.all()

    profile = UserProfile.objects.filter(customer=customer).first()

    if request.method == "POST":
        title = request.POST.get("what")
        location = request.POST.get("where")

        url =reverse("web:findjob")
        params = f"?title={title}&location={location}"
        return HttpResponseRedirect(f"{url}{params}")

    
    
    context = {
        "categories": categories,
        "profile": profile,
        
    }

    return render(request, "web/index.html",context=context )


@login_required(login_url="/login/")
def findjob(request):
    user = request.user
    customer = Customer.objects.get(user=user)
    profile = UserProfile.objects.filter(customer=customer).first()

    categories = Category.objects.all()
    job_locations = JobLocation.objects.all()
    job_types = ["Full Time", "Part Time", "Remote", "Freelance"]
    experience_levels = ["0-1 Years", "1-2 Years", "2-3 Years", "3-6 Years", "6+ Years"]

    jobs = Job.objects.all()
    instances = jobs  # Always start with all jobs

    # This handles direct clicks from homepage categories
    category_id = request.GET.get("category")
    if category_id:
        instances = instances.filter(category_id=category_id)

    # Other filters
    selected_category = request.GET.get('category_name')  # use different name to avoid clash
    selected_types = request.GET.getlist('job_type')
    selected_location = request.GET.get('location')
    selected_experience = request.GET.getlist('experience')
    title = request.GET.get("title", "")
    location = request.GET.get("location", "")

    if selected_category and selected_category != "All":
        instances = instances.filter(category__name=selected_category)

    if selected_types:
        instances = instances.filter(job_category__in=selected_types)

    if selected_location and selected_location != "Anywhere":
        instances = instances.filter(job_location__location_name=selected_location)

    if selected_experience:
        instances = instances.filter(experience__in=selected_experience)

    if title:
        instances = instances.filter(title__icontains=title)

    if location:
        instances = instances.filter(job_location__location_name__icontains=location)

    # PAGINATION
    paginator = Paginator(instances, 2)  # Show 5 jobs per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'categories': categories,
        'job_locations': job_locations,
        'instances': page_obj,  # pass the paginated object
        'profile': profile,
        'job_types': job_types,
        'experience_levels': experience_levels,
        'selected_category': selected_category,
        'selected_types': selected_types,
        'selected_location': selected_location,
        'selected_experience': selected_experience,
        'page_obj': page_obj,  # pass page_obj for template usage
    }

    return render(request, "web/findjob.html", context)






@login_required(login_url="/login/")
def about(request):
    return render(request,"web/about.html")

def login(request):
    if request.method == 'POST':
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(email = email, password = password)

        if user is not None:
            auth_login(request,user)
            return HttpResponseRedirect(reverse("web:index"))
        else:
            context = {
                "error" : True,
                "message" : "Invalid email or password"
            }
            return render(request,"web/login.html",context=context)
    else:
        return render(request,"web/login.html")

def register(request):
    if request.method == 'POST':
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():
             context ={
                'error': True,
                'message' : 'Email is already exist'
            }
             return render(request,"web/register.html",context=context)
        else:
            user = User.objects.create_user(
                first_name=first_name,
                last_name=last_name, 
                email=email, 
                password=password,
                is_customer = True
            )

            user.save()
                
            customer = Customer.objects.create(
                user = user
            )

            customer.save()
            return HttpResponseRedirect(reverse('web:login'))
    else:
        return render(request,"web/register.html")
    
def logout(request):
    auth_logout(request)
    return HttpResponseRedirect(reverse('web:login'))

@login_required(login_url="/login/")
def profile(request):
    user = request.user
    customer = Customer.objects.get(user=user)

    if UserProfile.objects.filter(customer=customer).exists():
        profile = UserProfile.objects.get(customer=customer)
    else:
        profile = None

    context = {
        "profile" : profile,
    }

    return render(request, 'web/profile.html',context=context)


@login_required(login_url="/login/")
def create_profile(request):
    user = request.user
    customer = Customer.objects.get(user=user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES)
        if form.is_valid():
            user_profile = form.save(commit=False)
            user_profile.customer = customer
            user_profile.save()
            return HttpResponseRedirect(reverse('web:profile'))  
        else:
            message = generate_form_errors(form)
            context = {
                "form": form,
                "errors": True,
                "message": message,
            }
            return render(request, 'web/create_profile.html', context=context)
    
    else:
        form = UserProfileForm()
        context = {
            "form": form,
        }
        return render(request, 'web/create_profile.html', context=context)
    

@login_required(login_url="/login/")
def select_category(request, id):
    user = request.user
    customer = Customer.objects.get(user=user)
    profile = UserProfile.objects.filter(customer=customer).first()

    # Get the selected category or return 404
    selected_category = get_object_or_404(Category, id=id)

    # Redirect to findjob with category as query parameter
    url = reverse("web:findjob")
    params = f"?category={selected_category.id}"
    return HttpResponseRedirect(f"{url}{params}")

def contact(request):
    return render(request,"web/contact.html")



@login_required(login_url="/login/")
def apply_job(request, id):
    user = request.user
    job = get_object_or_404(Job, pk=id)


    # Check if already applied
    if JobApplication.objects.filter(job=job, user=user).exists():
        messages.warning(request, "You have already applied for this job.")
        return HttpResponseRedirect('web:findjob', id=id)  # adjust as needed

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.user = user
            application.save()
            messages.success(request, "Application submitted successfully.")
            return HttpResponseRedirect('web:findjob', id=id)  # adjust as needed
    else:
        form = JobApplicationForm()
        context = {
            'job': job,
            'form': form,
        }

    return render(request, 'web/apply_job.html',context=context)

    

    


    


