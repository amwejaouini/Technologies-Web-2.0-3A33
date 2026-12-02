from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView

from .models import Doctor, Patient


# Q2
def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


# Q3 (version partie IV, fonction) : à remplacer par la classe ci-dessous en partie V
# def ListMedecin(request):
#     doctors = Doctor.objects.prefetch_related('specialties').order_by('username')
#     return render(request, 'AccountApp/liste_medecins.html', {'doctors': doctors})

# Q8 (partie V) : même nom, même template
class ListMedecin(ListView):
    model = Doctor
    template_name = 'liste_medecins.html'      # kenet 'AccountApp/liste_medecins.html'
    context_object_name = 'doctors'
    ordering = ['username']



def DetailMedecin(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)      # lève Http404 si absent
    rdvs = doctor.appointments.select_related('patient')
    return render(request, 'detail_medecin.html', {'doctor': doctor, 'rdvs': rdvs})



class ListPatient(ListView):
    model = Patient
    template_name = 'liste_patients.html'
    context_object_name = 'patients'
    ordering = ['last_name']
def accueil(request):
    return render(request, 'accueil.html')
        




# Create your views here.
