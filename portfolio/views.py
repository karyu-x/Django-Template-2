from django.http import HttpResponse
from django.core.paginator import Paginator # разбивает QuerySet на страницы
from django.shortcuts import render, get_object_or_404 # отдаём HTML-шаблон с контекстом
from .models import Project, Skill # ваши модели

def index(request):
    qs = Project.objects.all().prefetch_related("technology")
    skill = request.GET.get("skill")
    q = request.GET.get("q")
    
    if skill:
        qs = qs.filter(technology__name__iexact=skill)
    if q:
        qs = qs.filter(title__icontains=q) | qs.filter(description__icontains=q)

    paginator = Paginator(qs, 1)  # 2 карточек на страницу
    page = paginator.get_page(request.GET.get("page"))

    return render(request, "pages/index.html", {
        "page_obj": page, "skills": Skill.objects.all(),
        "current_skill": skill or "", "q": q or "",
    })

def project_detail(request, slug):
    project = get_object_or_404(
        Project.objects.prefetch_related("technology"),
        slug=slug
    )
    return render(request, "pages/project_detail.html", {"project": project})


def projects_list(request):
    return HttpResponse("Projects")

def contact(request):
    return HttpResponse("Contact")