from rest_framework.routers import DefaultRouter
from .views import (
    RoleViewSet, AccessPolicyViewSet, DocumentViewSet,
    AuditLogViewSet, ComplianceReportViewSet,
    ApprovalWorkflowViewSet, ApprovalRequestViewSet
)

router = DefaultRouter()
router.register(r'roles', RoleViewSet)
router.register(r'policies', AccessPolicyViewSet)
router.register(r'documents', DocumentViewSet)
router.register(r'audit-logs', AuditLogViewSet)
router.register(r'reports', ComplianceReportViewSet)
router.register(r'workflows', ApprovalWorkflowViewSet)
router.register(r'approval-requests', ApprovalRequestViewSet)

urlpatterns = router.urls
