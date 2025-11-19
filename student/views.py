from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'home.html')

def contact(request):
    name = ""

    # when user submits the form
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # Here, you can process the data as needed (e.g., save to database, send email, etc.)   
        print(f"Received contact form submission: Name={name}, Email={email}, Message={message}")
        return render(request, 'contact.html', {'name': name})

    # when user accesses the contact page (GET)
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')