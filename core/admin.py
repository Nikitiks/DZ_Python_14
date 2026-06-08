from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.timezone import now
from django.db.models import Count
from .models import *
from .forms import *
# Register your models here.

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    form =ReviewAdminForm

    list_display = ('id','username','text','is_deleted','create_at','film_id')
    list_filter = ('username','is_deleted')
    search_fields = ('username','film_id')
    ordering =('create_at',)
    fields = [('username'),'text','film']

    def has_module_permission(self, request):
        return request.user.has_perm('core.can_moderate_reviews') or request.user.is_superuser or request.user.is_staff
    
    def has_view_permission(self, request, obj=None):
        return request.user.has_perm('core.can_moderate_reviews') or request.user.is_superuser or request.user.is_staff
    
    def has_add_permission(self, request):
        return request.user.is_superuser or request.user.is_staff
    
    def has_change_permission(self, request, obj = None):
        return request.user.has_perm('core.can_moderate_reviews') or request.user.is_superuser or request.user.is_staff
    
    def has_delete_permission(self, request, obj = None):
        return request.user.has_perm('core.can_moderate_reviews') or request.user.is_superuser or request.user.is_staff

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    form = GenreAdminForm

    list_display = ('id','name','films_count')
    list_filter = ('name',)
    search_fields = ('name',)
    ordering = ('name',)
    fields = [
        'name'
    ]

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        qs = qs.annotate(films_count=Count('films'))
        return qs

    @admin.display(description='Фильмов')
    def films_count(self, obj:Genre):
        return obj.films_count
    
    def has_module_permission(self, request):
        return request.user.is_staff or request.user.is_superuser

    def has_view_permission(self, request, obj=None):
        return request.user.is_staff or request.user.is_superuser

    def has_change_permission(self, request, obj = None):
        return request.user.is_staff or request.user.is_superuser
    
    def has_delete_permission(self, request, obj = None):
        return request.user.is_staff or request.user.is_superuser

    def has_add_permission(self, request):
        return request.user.is_superuser

@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    form = FilmAdminForm

    list_display = ('id','title','description','country','imageUrl','rating','genres','reviews_count')

    list_filter = ('title','rating')
    ordering = ('title','rating')
    search_fields = ('title',)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        qs = qs.annotate(reviews_count=Count('reviews'))
        return qs
    
    @admin.display(description='Жанры')
    def genres(self,obj:Film):
        return ', '.join(g.name for g in obj.genre.all())

    @admin.display(description='Отзывов')
    def reviews_count(self, obj:Film):
        return obj.reviews_count
    
    def has_module_permission(self, request):
        return request.user.is_staff or request.user.is_superuser

    def has_view_permission(self, request, obj=None):
        return request.user.is_staff or request.user.is_superuser

    def has_change_permission(self, request, obj = None):
        return request.user.is_superuser
    
    def has_delete_permission(self, request, obj = None):
        return request.user.is_staff or request.user.is_superuser

    def has_add_permission(self, request):
        return request.user.is_superuser