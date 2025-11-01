from django.shortcuts import render
from django.http import HttpResponse
from .models import Role, ApprovalRequest, Document, ComplianceReport

def home(request):
    total_roles = Role.objects.count()
    total_approvals = ApprovalRequest.objects.count()
    pending_approvals = ApprovalRequest.objects.filter(status='pending').count()
    total_documents = Document.objects.count()
    total_compliance_reports = ComplianceReport.objects.count()

    context = {
        'total_roles': total_roles,
        'total_approvals': total_approvals,
        'pending_approvals': pending_approvals,
        'total_documents': total_documents,
        'total_compliance_reports': total_compliance_reports,
    }

    return render(request, 'dashboard.html', context)
