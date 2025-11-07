from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Project, Skill

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    search_fields = ("name",)  # Добавим поиск по имени навыка
    list_display = ("name",)  # Отображаем только имя
    list_filter = ("name",)  # Можно фильтровать по имени


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "thumb")  # Показываем заголовки столбцов
    search_fields = ("title", "slug", "description")
    list_filter = ("technology",)  # Фильтрация по технологии
    prepopulated_fields = {"slug": ("title",)}  # С автоматическим созданием slug из title
    filter_horizontal = ("technology",)  # Для ManyToMany поля `technology`

    def thumb(self, obj):
        # Если изображение есть, показываем его миниатюру
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="height:40px;border-radius:6px;">')
        return "—"  # Если изображения нет, показываем дефолтное значение
    thumb.short_description = "Image"  # Название столбца