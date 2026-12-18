from django.contrib import admin
from .models import User, Profile
from django.contrib.auth.admin import UserAdmin

# Register your models here.
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('email', 'is_superuser', 'is_active')
    list_filter = ('email', 'is_superuser', 'is_active')
    search_fields = ('email',)
    ordering = ('email',)
    fieldsets = (
        ("User Info", {"fields": ('email', 'password')}),
        ("Permissions", {"fields": ('is_staff', 'is_superuser', 'is_active')}),
        ("Group Permissions", {"fields": ('groups', 'user_permissions')}),
        ("Important Date", {"fields": ('last_login',)})
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "email", "password1", "password2", "is_staff",
                "is_active", "is_superuser"
            )}
        ),
    )

class ProfileAdmin(admin.ModelAdmin):
    model = Profile
    list_display = ('first_name', 'last_name', 'description', 'created_date')
    search_fields = ('first_name', 'last_name', 'description')
    ordering = ('created_date',)

admin.site.register(User, CustomUserAdmin)
admin.site.register(Profile, ProfileAdmin)