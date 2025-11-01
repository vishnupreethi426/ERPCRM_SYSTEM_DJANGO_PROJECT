from django.db import models

class Role(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class ApprovalWorkflow(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class ComplianceReport(models.Model):
    title = models.CharField(max_length=200)
    report_date = models.DateField()
    status = models.CharField(max_length=50, default='Pending')
    remarks = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title


class AuditLog(models.Model):
    user = models.CharField(max_length=100, blank=True, null=True)
    action = models.CharField(max_length=255)
    resource = models.CharField(max_length=200, blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    details = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user} - {self.action} ({self.resource})"


class Document(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True, null=True)
    signature_status = models.CharField(max_length=50, default='Unsigned')
    signature_url = models.URLField(blank=True, null=True)


    def __str__(self):
        return self.title


class ApprovalRequest(models.Model):
    requester = models.CharField(max_length=100)
    document = models.ForeignKey(Document, on_delete=models.CASCADE)
    workflow = models.ForeignKey(ApprovalWorkflow, on_delete=models.CASCADE, null=True, blank=True)
    status = models.CharField(max_length=50, default='Pending')
    requested_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.requester} - {self.status}"


class AccessPolicy(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.CharField(max_length=100)
    module = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.role.name} - {self.permission}"
