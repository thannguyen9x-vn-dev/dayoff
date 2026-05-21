from django.utils import timezone
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from users.permissions import IsManager
from .models import LeaveRequest, LeaveBalance
from .serializers import LeaveRequestSerializer, LeaveRequestReviewSerializer, LeaveBalanceSerializer


class LeaveRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = LeaveRequestSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_manager:
            # Managers see their whole department
            qs = LeaveRequest.objects.filter(user__department=user.department)
        else:
            qs = LeaveRequest.objects.filter(user=user)

        status_filter = self.request.query_params.get('status')
        if status_filter:
            qs = qs.filter(status=status_filter)

        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class LeaveRequestDetailView(generics.RetrieveDestroyAPIView):
    serializer_class = LeaveRequestSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_manager:
            return LeaveRequest.objects.filter(user__department=user.department)
        return LeaveRequest.objects.filter(user=user)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance.status != LeaveRequest.Status.PENDING:
            return Response(
                {'detail': 'Only pending requests can be cancelled.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)


class LeaveRequestReviewView(APIView):
    permission_classes = [IsManager]

    def patch(self, request, pk):
        try:
            leave = LeaveRequest.objects.get(pk=pk, user__department=request.user.department)
        except LeaveRequest.DoesNotExist:
            return Response({'detail': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)

        if leave.status != LeaveRequest.Status.PENDING:
            return Response({'detail': 'Request already reviewed.'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = LeaveRequestReviewSerializer(leave, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save(reviewed_by=request.user, reviewed_at=timezone.now())

        return Response(LeaveRequestSerializer(leave).data)


class LeaveBalanceView(generics.RetrieveAPIView):
    serializer_class = LeaveBalanceSerializer

    def get_object(self):
        balance, _ = LeaveBalance.objects.get_or_create(user=self.request.user)
        return balance
