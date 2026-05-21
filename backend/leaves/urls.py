from django.urls import path
from .views import LeaveRequestListCreateView, LeaveRequestDetailView, LeaveRequestReviewView, LeaveBalanceView

urlpatterns = [
    path('leaves/', LeaveRequestListCreateView.as_view(), name='leave-list-create'),
    path('leaves/<int:pk>/', LeaveRequestDetailView.as_view(), name='leave-detail'),
    path('leaves/<int:pk>/review/', LeaveRequestReviewView.as_view(), name='leave-review'),
    path('leaves/balance/', LeaveBalanceView.as_view(), name='leave-balance'),
]
