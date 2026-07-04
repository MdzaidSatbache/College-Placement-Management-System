from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import Student_SignUpForm,UsdForm,dispstuForm,company_SignUpForm,ccdForm,jobposForm
from django.contrib.auth.models import Group
from django.contrib.auth import authenticate
from django.http import HttpResponse
from django.views.generic.edit import CreateView
from campus.models import stu_details,comp_details,job_pos,applied_jobs
from django.core.mail import EmailMessage
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.generic import TemplateView
from django.utils.decorators import method_decorator

# Create your views here
def  student_login(request):
    if request.user.is_authenticated and request.user.groups.filter(name='student').exists():
        return render(request,'campus/stulog.html')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if request.user.groups.filter(name='student').exists():
             return render(request, 'campus/stulog.html', {'form': form})
            else:
                logout(request)
                return render(request, 'campus/student_login.html', {'form': form})
        else:
            return render(request, 'campus/student_login.html', {'form': form})


    else:
        form = AuthenticationForm()
        return render(request, 'campus/student_login.html', {'form': form})

def  home(request):
    return render(request,'campus/home.html')

def pagelogout(request):
        logout(request)

        return redirect('http://127.0.0.1:8000/')


from django.contrib.auth.models import Group
from django.shortcuts import render, redirect
from .forms import Student_SignUpForm

def student_register(request):
    if request.method == 'POST':
        form = Student_SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()

            # Check if the 'student' group exists; if not, create it
            group, created = Group.objects.get_or_create(name='student')

            # Add the user to the 'student' group
            user.groups.add(group)

            # Authenticate and log in the user
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)

            return redirect('student_login')  # Redirect to login page after registration
        else:
            return render(request, 'campus/register.html', {'form': form})
    else:
        form = Student_SignUpForm()
        return render(request, 'campus/register.html', {'form': form})
from django.shortcuts import render
from django.contrib import messages
from django.http import HttpResponse
from .forms import UsdForm
from .models import stu_details

from django.shortcuts import render
from django.contrib import messages
from .forms import UsdForm
from .models import stu_details
from django.http import HttpResponse

def usd(request):
    if request.user.is_authenticated and request.user.groups.filter(name='student').exists():
        if request.method == "POST":
            form = UsdForm(request.POST)
            if form.is_valid():
                stu = request.user.username
                # Get or create the student details
                post, created = stu_details.objects.get_or_create(username=stu)

                # Save the form fields to the model
                post.name = form.cleaned_data['name']
                post.phone_number = form.cleaned_data['phone_number']
                post.dob = form.cleaned_data['dob']
                post.email = form.cleaned_data['email']
                post.languages = form.cleaned_data['languages']
                post.certifications_count = form.cleaned_data['certifications_count']
                post.internship = form.cleaned_data['internship']
                post.class_10_cgpa = form.cleaned_data['class_10_cgpa']
                post.class_12_percentage = form.cleaned_data['class_12_percentage']
                post.cgpa_Btech = form.cleaned_data['cgpa_Btech']  # Save cgpa_Btech
                post.registration_number = form.cleaned_data['registration_number']  # Save registration number
                post.place = form.cleaned_data['place']
                post.gender = form.cleaned_data['gender']
                post.fathers_name = form.cleaned_data['fathers_name']
                post.mothers_name = form.cleaned_data['mothers_name']
                post.sop = form.cleaned_data['sop']
                post.branch = form.cleaned_data['branch']
                
                post.save()  # Save the updated or created student details

                # Add a success message
                messages.success(request, 'Your details have been successfully updated!')
                return render(request, 'campus/usd.html', {'form': form})

            else:
                # Debugging form errors
                print(form.errors)  # This will print the validation errors to your console
                return render(request, 'campus/usd.html', {'form': form})

        else:
            # For GET requests, populate the form with existing data
            stu = request.user.username
            post, created = stu_details.objects.get_or_create(username=stu)

            form = UsdForm(initial={
                'name': post.name if post.name else '',
                'phone_number': post.phone_number,
                'dob': post.dob,
                'email': post.email,
                'languages': post.languages,
                'certifications_count': post.certifications_count,
                'internship': post.internship,
                'class_12_percentage': post.class_12_percentage,
                'class_10_cgpa': post.class_10_cgpa,
                'branch': post.branch,
                'cgpa_Btech': post.cgpa_Btech,
                'place': post.place,
                'gender': post.gender,
                'fathers_name': post.fathers_name,
                'mothers_name': post.mothers_name,
                'sop': post.sop,
                'registration_number': post.registration_number,  # Populate registration number
            })

            return render(request, 'campus/usd.html', {'form': form})

    else:
        return HttpResponse("<h1>You are not logged in.</h1>")


from django.shortcuts import render
from django.http import HttpResponse
from .models import stu_details
from .forms import dispstuForm

def dispstu(request):
    if request.user.is_authenticated and request.user.groups.filter(name='student').exists():
        stu = request.user.username
        try:
            post = stu_details.objects.get(username=stu)  # Use get instead of filter to fetch a single object
        except stu_details.DoesNotExist:
            post = None  # Handle the case if no student record is found

        form = dispstuForm()

        return render(request, 'campus/dispstu.html', {'form': form, 'post': post})
    else:
        return HttpResponse("<h1>You are not logged in</h1>")

from django.contrib.auth.models import Group
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from .forms import company_SignUpForm
from .models import comp_details

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .forms import company_SignUpForm
from .models import comp_details
from django.contrib.auth.models import Group

from django.contrib.auth.models import Group
from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login
from .forms import company_SignUpForm
from .models import comp_details

def company_register(request):
    if request.method == 'POST':
        form = company_SignUpForm(request.POST)
        
        if form.is_valid():
            # Check if the company already exists
            username = form.cleaned_data.get('username')
            if comp_details.objects.filter(username=username).exists():
                messages.error(request, 'This company has already applied.')
                return redirect('company_register')  # Redirect to the registration page if already applied

            # If the company does not exist, proceed with registration
            user = form.save()

            # Ensure the 'company' group exists
            group, created = Group.objects.get_or_create(name='company')
            if created:
                messages.info(request, "'company' group was created.")

            user.groups.add(group)

            # Create the company details record
            a = comp_details()
            a.username = form.cleaned_data.get('username')
            a.company_name = form.cleaned_data.get('company_name')
            a.email = form.cleaned_data.get('email')
            a.est_year = form.cleaned_data.get('est_year')
            a.type = form.cleaned_data.get('type')
            a.about = form.cleaned_data.get('about')
            a.hr_name = form.cleaned_data.get('hr_name')
            a.hr_phn = form.cleaned_data.get('hr_phn')
            a.headquaters = form.cleaned_data.get('headquaters')
            a.save()

            # Authenticate and log the company in
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)

            # Redirect after successful registration
            return redirect('home')  # Replace with your desired redirect path

        else:
            return render(request, 'campus/register1.html', {'form': form})

    else:
        form = company_SignUpForm()
        return render(request, 'campus/register1.html', {'form': form})

def  company_login(request):
    if request.user.is_authenticated and request.user.groups.filter(name='company').exists():
        return render(request,'campus/comlog.html')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if request.user.groups.filter(name='company').exists():
             return render(request, 'campus/comlog.html', {'form': form})
            else:
                logout(request)
                return render(request, 'campus/company_login.html', {'form': form})
        else:
            return render(request, 'campus/company_login.html', {'form': form})
    else:
        form = AuthenticationForm()
        return render(request, 'campus/company_login.html', {'form': form})




def ccd(request):
 if  request.user.is_authenticated and request.user.groups.filter(name='company').exists():
    if request.method == "POST":
            form=ccdForm(request.POST)
            if form.is_valid():
                stu = request.user.username
                post = comp_details.objects.filter(username=stu)
                x= request.POST.get('hr_name')
                y=request.POST.get('hr_phn')
                z=request.POST.get('about')
                j=post[0]
                j.hr_name =x
                j.hr_phn = y
                j.about=z
                j.save()
                return render(request, 'campus/comlog.html')

    else:
        stu = request.user.username
        post = comp_details.objects.filter(username=stu)
        x = post[0].hr_name
        x=str(x)
        y = post[0].hr_phn
        z=post[0].about
        form=ccdForm()
        return render(request, 'campus/ccd.html', {'form': form,'x':x,'y':y,'z':z})
 else:
     return HttpResponse("<h1>u r not logged in</h1>")



def jobpos(request):
    if request.user.is_authenticated and request.user.groups.filter(name='company').exists():
        if request.method == "POST":
            form = jobposForm(request.POST)
            if form.is_valid():
                    model_instance = form.save(commit=False)
                    model_instance.save()
                    return render(request,'campus/comlog.html')
            else:
                return render(request, 'campus/jobpos.html', {'form': form})
        else:
            form = jobposForm()
            x = request.user.username
            y = comp_details.objects.filter(username=x)
            y = str(y[0].company_name)
            y=y.split()
            y1=""
            for i in y:
                y1=y1+"_"+i
            y1=y1[1:len(y1)]
            print(y)

            return render(request, 'campus/jobpos.html', {'form': form,'x':x,'y':y1})
    else:
        return HttpResponse("<h1>u r not logged in</h1>")

def jd(request):
    if request.user.is_authenticated and request.user.groups.filter(name='company').exists():
        if request.method == "POST":
                    s=""
                    print("hiiiiiii")
                    book=job_pos.objects.filter(job_id=request.POST.get("job_id"))
                    print(len(book))
                    if(len(book)!=1):
                        s="wrong job id try again"
                        return render(request, 'campus/jd.html',{'s':s})
                    book=book[0]
                    book.designation=request.POST.get("designation")
                    book.salary=request.POST.get("salary")
                    book.bond_years=request.POST.get("bond_years")
                    book.information_technology=request.POST.get("information_technology")
                    book.mech=request.POST.get("mech")
                    book.civil=request.POST.get("civil")
                    book.ece=request.POST.get("ece")
                    book.eee=request.POST.get("eee")
                    book.chemical=request.POST.get("chemical")
                    book.cse=request.POST.get("cse")
                    book.save()
                    return render(request,'campus/comlog.html',{'s':s})


        else:
            x = request.user.username
            y = comp_details.objects.filter(username=x)
            y = str(y[0].company_name)
            y=y.split()
            y1=""
            for i in y:
                y1=y1+"_"+i
            y1=y1[1:len(y1)]

            return render(request, 'campus/jd.html', {'x':x,'y':y1})
    else:
        return HttpResponse("<h1>u r not logged in</h1>")


def deletevacan(request):
    if request.user.is_authenticated and request.user.groups.filter(name='company').exists():
        if request.method == "POST":
                    s=""
                    book=job_pos.objects.filter(job_id=request.POST.get("jobid"))
                    print(len(book))
                    if(len(book)!=1):
                        s="wrong job id try again"
                        return render(request, 'campus/jobdelete.html',{'s':s})
                    applied_jobs.objects.filter(job_id=book[0]).delete()
                    book[0].delete()
                    s="deleted succssefully"
                    return render(request,'campus/comlog.html',{'s':s})


        else:

            return render(request, 'campus/jobdelete.html')
    else:
        return HttpResponse("<h1>u r not logged in</h1>")

def viewpos(request):
    if request.user.is_authenticated and request.user.groups.filter(name='company').exists():
        x = request.user.username
        y = job_pos.objects.filter(username=x)
        s=""
        print(y)
        if(len(y)==0):
            s="no vacancies posted"
        return render(request, 'campus/viewpos.html',{'y':y,'s':s})
    else:
        return HttpResponse("<h1>u r not logged in</h1>")


def applyjob(request):
    if request.user.is_authenticated and request.user.groups.filter(name='student').exists():
        s = ""
        y = []
        if request.method == "POST":
            sal = request.POST.get("salary")
            bon = request.POST.get("years")
            x = request.user.username
            b = stu_details.objects.filter(username=x)
            b = str(b[0].branch)
            
            # Fetching job positions based on preferences
            if b == "it":
                y = job_pos.objects.filter(salary__gte=sal, bond_years__lte=bon, information_technology="yes").order_by('salary')
            elif b == "cse":
                y = job_pos.objects.filter(salary__gte=sal, bond_years__lte=bon, cse="yes").order_by('salary')
            elif b == "me":
                y = job_pos.objects.filter(salary__gte=sal, bond_years__lte=bon, mech="yes").order_by('salary')
            elif b == "ce":
                y = job_pos.objects.filter(salary__gte=sal, bond_years__lte=bon, civil="yes").order_by('salary')
            elif b == "eee":
                y = job_pos.objects.filter(salary__gte=sal, bond_years__lte=bon, eee="yes").order_by('salary')
            elif b == "ece":
                y = job_pos.objects.filter(salary__gte=sal, bond_years__lte=bon, ece="yes").order_by('salary')
            elif b == "ch":
                y = job_pos.objects.filter(salary__gte=sal, bond_years__lte=bon, chemical="yes").order_by('salary')
                
            # If no matching job positions are found
            if len(y) == 0:
                s = "No vacancies for this preference"
                return render(request, 'campus/applyjob.html', {'s': s})
            else:
                return render(request, 'campus/applyjob.html', {'y': y, 's': s})
        else:
            return render(request, 'campus/applyjob.html', {'y': y, 's': s})
    else:
        return HttpResponse("<h1>You are not logged in</h1>")



def apply(request, opt):
    if request.user.is_authenticated and request.user.groups.filter(name='student').exists():
        if request.method == "POST":
            x = request.user.username
            
            # Check if the student has already applied to this job
            if applied_jobs.objects.filter(student_id=x, job_id=opt).exists():
                # If the student has already applied, show an error message
                return HttpResponse("<h1>You have already applied for this job</h1>")
            
            # Fetch company username for the job
            company_username = job_pos.objects.filter(job_id=opt)[0].username
            
            # Create a new job application
            job = applied_jobs()
            job.student_id = x
            job.company_id = company_username
            job.job_id = opt
            job.save()
            
            return HttpResponse("<h1>You have successfully applied to the job... All the best!</h1>")
        else:
            # Display company details for the job position
            company_username = job_pos.objects.filter(job_id=opt)[0].username
            company_details = comp_details.objects.filter(username=company_username)
            return render(request, 'campus/compdisp.html', {'post': company_details[0]})
    else:
        return HttpResponse("<h1>You are not logged in</h1>")



def selectstu(request):
    y=[]
    s=""
    if request.user.is_authenticated and request.user.groups.filter(name='company').exists():
        if request.method == "POST":
             jobid=request.POST.get("jobid")
             u=request.user.username
             x=len(job_pos.objects.filter(job_id=jobid,username=u))
             if(x==0):
                 s="enter correct job id"
                 return render(request, 'campus/sstu.html', {'y': y,'s':s})
             x=len(applied_jobs.objects.filter(job_id=jobid,company_id=u))
             if(x==0):
                s = "sorry no one applied"
                return render(request, 'campus/sstu.html', {'y': y, 's': s})
             tenth=request.POST.get("tenth")
             twth=request.POST.get("twth")
             btech=request.POST.get("btech")
             x = applied_jobs.objects.filter(job_id=jobid,company_id=u).values('student_id')
             y=[]
             print(x)
             y=[]
             
             print("the total number is",len(y))
             for i in x:
                 b=stu_details.objects.filter(class_10_cgpa__gte=tenth,class_12_percentage__gte=twth,cgpa_Btech__gte=btech,username=i['student_id'])
                 if(b.count()>0):
                   y.append(b)
             print("the total number is",len(y))
             if(len(y)==0):
                 s = "requirements not satisfied"
                 return render(request, 'campus/sstu.html', {'y': y, 's': s})
             else:
                 print(y)
                 return render(request, 'campus/sstu.html', {'y': y, 's': s})


        else:
          return render(request, 'campus/sstu.html', {'y': y})

    else:
        return HttpResponse("<h1>u r not logged in</h1>")


def stumail(request,opt):
    if request.user.is_authenticated and request.user.groups.filter(name='company').exists():
        if request.method=="POST":
            recv=stu_details.objects.filter(username=opt)[0].email
            name=stu_details.objects.filter(username=opt)[0].name
            p=request.user.username
            p=comp_details.objects.filter(username=p)[0].company_name
            print(recv,p)
            subject="call letter from "+p
            body="Congratlations!!!"+str(name)+" you are selected for the interview ,the date for the interview will be anounced by your Placement Officer"
            email = EmailMessage(subject, body, to=[recv])
            email.send()

            return HttpResponse("<h1>mail sent </h1>")


        else:
            print("hiiiii")
            x=stu_details.objects.filter(username=opt)
            print(x)
            return render(request,'campus/showstudent.html',{'post':x[0]})

    else:
        return HttpResponse("<h1>u r not logged in</h1>")

