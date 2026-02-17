from django.http import HttpResponse
from .models import TextRecord

def add(request):
    text = request.GET.get("text", "Default Text")
    TextRecord.objects.create(content=text)
    return HttpResponse("Record added successfully!")

def show(request):
    records = TextRecord.objects.all()
    output = ""
    for r in records:
        output += r.content + "<br>"
    return HttpResponse(output)
