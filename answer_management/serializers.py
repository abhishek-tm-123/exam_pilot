
from rest_framework import serializers

from answer_management.models import Answer

from questions_management.models import Question


class AnswerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Answer

        fields = "__all__"

        read_only_fields = [
            "id",
            "mark",
            "remark",
            "created_at",
            "updated_at",
            "submission",
            "question"
        ]

class EvaluateSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Answer
        
        fields = "__all__"
        
        read_only_fields = [
            "id",
            "answer_text",
            "created_at",
            "updated_at",
            "submission",
            "question"
        ]
    
    
    def validate(self, validated_data):

        mark = validated_data.get("mark")

        if mark is not None:
            if mark > self.instance.question.max_mark:
                raise serializers.ValidationError({
                    "mark": "Invalid mark"
                })

        return validated_data