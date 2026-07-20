from django.shortcuts import render, redirect, get_object_or_404
import os
from django.conf import settings
from django.core.mail import send_mail
from .forms import ContactForm
from .models import Service,TeamMember, PortfolioItem,ContactMessage, Category  

def index(request):
    projects = PortfolioItem.objects.all().order_by('-position')[:2]
    services = Service.objects.all().order_by('position')[:6]
    featured_projects = PortfolioItem.objects.all().order_by('position')[:6]
    team_members = TeamMember.objects.all().order_by('no')[:4]
    categories = Category.objects.filter(portfolio_items__isnull=False).distinct()
    return render(request, 'index.html', {
        'projects': projects,
        'services': services,
        'featured_projects': featured_projects,
        'team_members': team_members,
        'categories': categories,
    })

def about(request):
    team_members = TeamMember.objects.all().order_by('no')
    projects = PortfolioItem.objects.all().order_by('-position')[:2]
    return render(request, 'about.html', {'team_members': team_members, 'projects': projects})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Get cleaned data from the form
            name = form.cleaned_data['name']
            phone = form.cleaned_data['phone']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']

            # Save to database
            ContactMessage.objects.create(
                name=name,
                phone=phone,
                email=email,
                subject=subject,
                message=message
            )

            # Send an email (optional)
            send_mail(
                form.cleaned_data['subject'],
                form.cleaned_data['message'],
                form.cleaned_data['email'],
                ['info@houtech.co.ke'],  # Replace with your email address
                fail_silently=True,
            )
            return redirect('contact_success')  # Redirect to a success page or similar
    else:
        projects = PortfolioItem.objects.all().order_by('-position')[:2]
        form = ContactForm()

    return render(request, 'contact.html', {'form': form,  'projects': projects})

def projects(request):
    portfolio_items = PortfolioItem.objects.all().order_by('position')
    projects = PortfolioItem.objects.all().order_by('-position')[:2]
    categories = Category.objects.filter(portfolio_items__isnull=False).distinct()
    return render(request, 'projects.html', {'portfolio_items': portfolio_items, 'projects': projects, 'categories': categories})

def services(request):
    services = Service.objects.all().order_by('position')
    projects = PortfolioItem.objects.all().order_by('-position')[:2]
    return render(request, 'services.html', {'services': services,  'projects': projects})

def team(request):
    team_members = TeamMember.objects.all().order_by('no')
    projects = PortfolioItem.objects.all().order_by('-position')[:2]
    return render(request, 'team.html', {'team_members': team_members,  'projects': projects})

def team_detail(request,pk):
    # Fetch the team member by primary key (pk)
    team_member = get_object_or_404(TeamMember, pk=pk)
    projects = PortfolioItem.objects.all().order_by('-position')[:2]
    context = {
        'team_member': team_member,
        'projects': projects
    }
    return render(request, 'team_detail.html',context)

def contact_success(request):
    return render(request, 'contact_success.html')

def gallery(request):
    """Display project photos and videos dropped into media/gallery/.

    The folder is scanned at request time, so new files added to
    media/gallery/ appear automatically without any database changes.
    """
    image_exts = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}
    video_exts = {'.mp4', '.webm', '.ogg', '.mov', '.m4v'}
    gallery_dir = os.path.join(settings.MEDIA_ROOT, 'gallery')
    images, videos = [], []

    def sort_key(name):
        stem = os.path.splitext(name)[0]
        return (0, int(stem)) if stem.isdigit() else (1, stem.lower())

    if os.path.isdir(gallery_dir):
        for name in sorted(os.listdir(gallery_dir), key=sort_key):
            ext = os.path.splitext(name)[1].lower()
            url = settings.MEDIA_URL + 'gallery/' + name
            if ext in image_exts:
                images.append(url)
            elif ext in video_exts:
                videos.append(url)

    projects = PortfolioItem.objects.all().order_by('-position')[:2]
    return render(request, 'gallery.html', {
        'images': images,
        'videos': videos,
        'projects': projects,
    })

def project_detail(request,pk):
    # Fetch the team member by primary key (pk)
    portfolio_item = get_object_or_404(PortfolioItem, pk=pk)
    projects = PortfolioItem.objects.all().order_by('-position')[:2]
    context = {
        'portfolio_item': portfolio_item,
        'projects': projects
    }
    return render(request, 'project_details.html',context)