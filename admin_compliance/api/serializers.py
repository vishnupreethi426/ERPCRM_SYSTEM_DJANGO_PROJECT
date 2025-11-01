from rest_framework import serializers
from django.contrib.auth.models import User
from admin_compliance.models import (
    Role, AccessPolicy, Document, AuditLog,
    ComplianceReport, ApprovalWorkflow, ApprovalRequest
)

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = "__all__"

class AccessPolicySerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessPolicy
        fields = "__all__"

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = '__all__'
        read_only_fields = ['uploaded_at']  # optional

    def create(self, validated_data):
        # Remove any unexpected fields before creating
        validated_data.pop('uploaded_by', None)
        return Document.objects.create(**validated_data)

class AuditLogSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = AuditLog
        fields = "__all__"

class ComplianceReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComplianceReport
        fields = "__all__"

class ApprovalWorkflowSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApprovalWorkflow
        fields = "__all__"

class ApprovalRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApprovalRequest
        fields = "__all__"
