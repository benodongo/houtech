from django.contrib import admin
from .models import Service, TeamMember,PortfolioItem,Category, ContactMessage

# Register your models here.

admin.site.register(Service)
admin.site.register(TeamMember)
admin.site.register(PortfolioItem)
admin.site.register(Category)
admin.site.register(ContactMessage)
