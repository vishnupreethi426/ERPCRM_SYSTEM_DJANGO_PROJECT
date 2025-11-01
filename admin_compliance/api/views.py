from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.utils import timezone
from django.contrib.auth.models import User
from admin_compliance.models import (
    Role, AccessPolicy, Document, AuditLog,
    ComplianceReport, ApprovalWorkflow, ApprovalRequest
)
from .serializers import (
    RoleSerializer, AccessPolicySerializer, DocumentSerializer, AuditLogSerializer,
    ComplianceReportSerializer, ApprovalWorkflowSerializer, ApprovalRequestSerializer
)

# Utility for logging actions
def log_action(user, action, resource, details=None):
    AuditLog.objects.create(
        user=user,
        action=action,
        resource=resource,
        details=details or {},
    )

# --- Role Management ---
class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer


# --- Access Policy ---
class AccessPolicyViewSet(viewsets.ModelViewSet):
    queryset = AccessPolicy.objects.all()
    serializer_class = AccessPolicySerializer


# --- Document Management ---
class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    def perform_create(self, serializer):
        document = serializer.save(uploaded_by=self.request.user)
        log_action(self.request.user, "UPLOAD", f"Document:{document.id}", {"title": document.title})


# --- Audit Logs ---
class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.all().order_by("-timestamp")
    serializer_class = AuditLogSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.query_params.get("user")
        resource = self.request.query_params.get("resource")
        if user:
            queryset = queryset.filter(user__username=user)
        if resource:
            queryset = queryset.filter(resource__icontains=resource)
        return queryset


# --- Compliance Reports ---
class ComplianceReportViewSet(viewsets.ModelViewSet):
    queryset = ComplianceReport.objects.all()
    serializer_class = ComplianceReportSerializer

    def perform_create(self, serializer):
        report = serializer.save()
        log_action(self.request.user, "GENERATE_REPORT", f"Report:{report.id}", {"date": str(report.report_date)})



# --- Approval Workflow ---
class ApprovalWorkflowViewSet(viewsets.ModelViewSet):
    queryset = ApprovalWorkflow.objects.all()
    serializer_class = ApprovalWorkflowSerializer


# --- Approval Requests ---
class ApprovalRequestViewSet(viewsets.ModelViewSet):
    queryset = ApprovalRequest.objects.all()
    serializer_class = ApprovalRequestSerializer

    @action(detail=True, methods=["patch"])
    def approve(self, request, pk=None):
        req = self.get_object()
        workflow_steps = req.workflow.steps
        if req.current_step < len(workflow_steps):
            req.current_step += 1
            req.save()
            log_action(request.user, "APPROVAL_STEP", f"ApprovalRequest:{req.id}", {"step": req.current_step})
            return Response({"message": "Step approved", "current_step": req.current_step})
        else:
            req.status = "approved"
            req.save()
            log_action(request.user, "APPROVED", f"ApprovalRequest:{req.id}")
            return Response({"message": "Workflow fully approved"})

    @action(detail=True, methods=["patch"])
    def reject(self, request, pk=None):
        req = self.get_object()
        req.status = "rejected"
        req.save()
        log_action(request.user, "REJECTED", f"ApprovalRequest:{req.id}")
        return Response({"message": "Workflow rejected"}) 