from django.http import JsonResponse
from django.shortcuts import render, redirect
from .models import ShortURL
import random, string

def index(request):
    return render(request, 'api/index.html')

def create_short_url(request):
    if request.method == "POST":
        long_url = request.POST.get("long_url")
        if not long_url:
            return JsonResponse({"error": "No URL provided"}, status=400)

        short_code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))

        url_obj = ShortURL.objects.create(original=long_url, code=short_code)

        full_short_url = request.build_absolute_uri(f'/{short_code}')

        return JsonResponse({"short_url": full_short_url})
    
    return JsonResponse({"error": "Invalid request"}, status=400)

def redirect_url(request, short_code):
    try:
        url_obj = ShortURL.objects.get(code=short_code)
        return redirect(url_obj.original)
    except ShortURL.DoesNotExist:
        return JsonResponse({"error": "URL not found"}, status=404)
