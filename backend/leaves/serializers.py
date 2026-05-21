from rest_framework import serializers
from .models import LeaveRequest, LeaveBalance
from users.serializers import UserSerializer


class LeaveRequestSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    reviewed_by = UserSerializer(read_only=True)
    duration_days = serializers.SerializerMethodField()

    class Meta:
        model = LeaveRequest
        fields = [
            'id', 'user', 'leave_type', 'start_date', 'end_date',
            'reason', 'status', 'reviewed_by', 'reviewed_at',
            'created_at', 'duration_days',
        ]
        read_only_fields = ['id', 'user', 'status', 'reviewed_by', 'reviewed_at', 'created_at']

    def get_duration_days(self, obj):
        return (obj.end_date - obj.start_date).days + 1

    def validate(self, attrs):
        if attrs['start_date'] > attrs['end_date']:
            raise serializers.ValidationError('Start date must be before end date.')
        return attrs


class LeaveRequestReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeaveRequest
        fields = ['status']

    def validate_status(self, value):
        if value not in (LeaveRequest.Status.APPROVED, LeaveRequest.Status.REJECTED):
            raise serializers.ValidationError('Status must be approved or rejected.')
        return value


class LeaveBalanceSerializer(serializers.ModelSerializer):
    annual_remaining = serializers.ReadOnlyField()
    sick_remaining = serializers.ReadOnlyField()

    class Meta:
        model = LeaveBalance
        fields = ['annual_total', 'sick_total', 'annual_used', 'sick_used', 'annual_remaining', 'sick_remaining']
