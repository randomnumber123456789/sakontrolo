from django.shortcuts import HttpResponse
from django.shortcuts import render

def films_view(request):
    films=["sherekilebi","maita nasosi","rac yvelaze dzalian gviyvars"]
    ratings={'sherekilebi':9,"maita nasosi":7,"rac yvelaze dzalian gviyvars":10}
    return render(request,'films.html',context={"films":films,"ratings":ratings})