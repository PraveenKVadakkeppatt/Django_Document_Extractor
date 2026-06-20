from docs.models import Document
from rest_framework import serializers



class DoumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = "__all__"

        read_only_fields = (
        "file_name",
        "file_type",
        "file_size",
        "status",
        "extracted_data",
        "error_message",
        "processing_started_at",
        "processing_completed_at",
        "created_at",
        "updated_at",
    )