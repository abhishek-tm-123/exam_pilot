from django.db.models import Avg
from rest_framework import serializers

from assessment_management.models import Assessment

from questions_management.models import Question
from questions_management.serializers import QuestionSerializer

from submission_management.models import Submission
from submission_management.serializers import SubmissionSerializer

from answer_management.models import Answer

from datetime import datetime

class AssessmentSerializer(serializers.ModelSerializer):
    question_count = serializers.SerializerMethodField(read_only=True)
    
    questions = serializers.SerializerMethodField(read_only=True)
    
    submission_count = serializers.SerializerMethodField(read_only=True)
    
    submissions = serializers.SerializerMethodField(read_only=True)
    
    average_mark = serializers.SerializerMethodField(read_only=True)
    
    
    class Meta:
        model = Assessment
        fields = "__all__"
        read_only_fields = ["id","slug","end_time","faculty","created_at","updated_at"]
        
    def get_question_count(self,obj):
        return Question.objects.filter(assessment = obj).count()
    
    def get_questions(self,obj):
        qs = Question.objects.filter(assessment = obj)
        serializer_instance = QuestionSerializer(qs,many=True)
        return serializer_instance.data
    
    def get_submission_count(self,obj):
        return Submission.objects.filter(assessment = obj).count()
    
    def get_submissions(self,obj):
        qs = Submission.objects.filter(assessment = obj)
        serializer_instance = SubmissionSerializer(qs,many=True)
        return serializer_instance.data
    
    def get_average_mark(self,obj):
        
        total_mark = Answer.objects.filter(submission__assessment=obj).aggregate(total=Avg('mark')).get("total")
        
        return total_mark
        
        
        
    def validate(self,validated_data):
        exam_date = validated_data.get("exam_date")
        if exam_date < datetime.today().date():
            raise serializers.ValidationError("invalid date")
        
        
        return validated_data