from django.shortcuts import render


def Test_view(request):
    return render(request, "test.html")
# Create your views here.
