from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from AccountApp.models import Patient
from .models import Appointment

STATUS_MAP = {
    'en-attente': Appointment.Status.PENDING,
    'confirme': Appointment.Status.CONFIRMED,
    'annule': Appointment.Status.CANCELLED,
}


# Q5 : liste selon le statut (re_path)
def rdv_par_statut(request, status):
    rdvs = (Appointment.objects.filter(status=STATUS_MAP[status])
            .select_related('doctor', 'patient'))
    return render(request, 'rdv_par_statut.html',
                  {'rdvs': rdvs, 'status': status})


# Q7 : détail d'un rdv d'un patient
def DetailRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(
        Appointment.objects.select_related('doctor', 'patient'),
        pk=rdv_id, patient_id=patient_id,      # 404 si absent ou autre patient
    )
    return render(request, 'detail_rdv.html', {'rdv': rdv})


# Q9.2 : MesRdv
class MesRdv(ListView):
    template_name = 'mes_rdv.html'
    context_object_name = 'rdvs'

    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['patient_id'])
        return (Appointment.objects.filter(patient=self.patient)
                .select_related('doctor').order_by('appointment_date'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context


# Q10 : modifier (seulement En attente, sans le statut)
class UpdateRdv(UpdateView):
    model = Appointment
    fields = ['appointment_date', 'reason']
    template_name = 'rdv_form.html'
    pk_url_kwarg = 'rdv_id'

    def get_queryset(self):
        return Appointment.objects.filter(
            patient_id=self.kwargs['patient_id'],
            status=Appointment.Status.PENDING,
        )

    def get_success_url(self):
        return reverse('mes_rdv', args=[self.kwargs['patient_id']])


# Q11 : annuler (POST)
@require_POST
def annuler_rdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(Appointment, pk=rdv_id, patient_id=patient_id)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save(update_fields=['status', 'updated_at'])
    return redirect('mes_rdv', patient_id=patient_id)


# Q12 : supprimer
class DeleteRdv(DeleteView):
    model = Appointment
    pk_url_kwarg = 'rdv_id'
    template_name = 'rdv_confirm_delete.html'
    success_url = reverse_lazy('liste_patients')

    def get_queryset(self):
        return Appointment.objects.filter(patient_id=self.kwargs['patient_id'])


# Q13 / Q14
class ListRdv(ListView):
    model = Appointment
    template_name = 'liste_rdv.html'
    context_object_name = 'rdvs'


class RdvDetailView(DetailView):
    model = Appointment
    template_name = 'rdv_detail.html'
    context_object_name = 'rdv'


# Q15 : prendre un rdv
class PrendreRdv(CreateView):
    model = Appointment
    fields = ['doctor', 'appointment_date', 'reason']
    template_name = 'rdv_form.html'

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, pk=kwargs['patient_id'])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.patient = self.patient
        form.instance.status = Appointment.Status.PENDING
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('mes_rdv', args=[self.patient.pk])