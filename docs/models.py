from pathlib import Path

from django.db import models
from django.utils.translation import gettext_lazy as _

from docs.validators import validate_document_file


class Document(models.Model):

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PROCESSING = "processing", "Processing"
        COMPLETED = "completed", "Completed"
        FAILED = "failed", "Failed"

    class FileType(models. TextChoices):
        PDF = "pdf", "Pdf"
        IMAGE = "image", "Image"
        EXCEL = "excel", "Excel"

    file = models.FileField(upload_to="documents/", validators=[validate_document_file])

    file_name = models.CharField(max_length=255)

    file_type = models.CharField(max_length=20, choices=FileType.choices, db_index=True)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True)

    error_message = models.TextField(null=True,blank=True)

    processing_started_at = models.DateTimeField(null=True,blank=True)

    processing_completed_at  = models.DateTimeField(null=True,blank=True)

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        db_table = "documents"
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):

        if self.file:

            self.file_name = Path(self.file.name).name

            extension = Path(self.file.name).suffix.lower()

            if extension == ".pdf":
                self.file_type = self.FileType.PDF

            elif extension in [".jpg",".jpeg",".png"]:
                self.file_type = self.FileType.IMAGE

            elif extension in [".xls",".xlsx"]:
                self.file_type = self.FileType.EXCEL

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Document #{self.pk} ({self.status})"
    


class PurchaseOrder(models.Model):
    document = models.OneToOneField(Document, on_delete=models.CASCADE)
    po_number = models.CharField(max_length=50, unique=True, null=False)
    vendor_name = models.CharField(max_length=255)
    vendor_address = models.TextField(null=True)
    document_date  = models.DateField()
    delivery_date = models.DateField()
    deliver_to = models.TextField(blank=True)
    raw_extraction = models.JSONField(default=dict)

    class Meta:
        indexes = [
            models.Index(fields=["po_number"]),
            models.Index(fields=["vendor_name"]),
            models.Index(fields=["document_date"]),
        ]

    def __str__(self):
        return self.po_number
    
class LineItem(models.Model):
    purchase_order = models.ForeignKey(PurchaseOrder, related_name="line_items",on_delete=models.CASCADE)
    item = models.CharField(max_length=255)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    tax_percent = models.DecimalField(max_digits=5, decimal_places=2)
    tax_amount = models.DecimalField(max_digits=12, decimal_places=2)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.item} - {self.purchase_order.po_number}"