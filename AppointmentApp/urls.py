from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.ListRdv.as_view(), name='liste_rdv'),                                   # Q13
    re_path(r'^rendez-vous/(?P<status>en-attente|confirme|annule)/$',
            views.rdv_par_statut, name='rdv_par_statut'),                                   # Q5
    path('detail/<int:pk>/', views.RdvDetailView.as_view(), name='rdv_detail'),             # Q14
    path('<int:patient_id>/', views.MesRdv.as_view(), name='mes_rdv'),                      # Q9.2
    path('<int:patient_id>/nouveau/', views.PrendreRdv.as_view(), name='prendre_rdv'),      # Q15
    path('<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name='detail_rdv'),             # Q7
    path('<int:patient_id>/<int:rdv_id>/modifier/', views.UpdateRdv.as_view(), name='update_rdv'),   # Q10
    path('<int:patient_id>/<int:rdv_id>/annuler/', views.annuler_rdv, name='annuler_rdv'),           # Q11
    path('<int:patient_id>/<int:rdv_id>/supprimer/', views.DeleteRdv.as_view(), name='delete_rdv'),  # Q12
]