from django.shortcuts import render,get_object_or_404

from rest_framework.generics import CreateAPIView,UpdateAPIView,RetrieveAPIView
from rest_framework import authentication, permissions, serializers

from answer_management.models import Answer
from answer_management.serializers import AnswerSerializer,EvaluateSerializer

from submission_management.models import Submission

from questions_management.models import Question

from accounts.permissions import IsFaculty

from services.ai import evaluate_answer


class AnswerCreateView(CreateAPIView):

    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        permissions.IsAuthenticated
    ]

    serializer_class = AnswerSerializer

    def perform_create(self, serializer):

        submission_id = self.kwargs.get("sub_id")
        
        submission_object = get_object_or_404(Submission,id=submission_id)
        
        if submission_object.student != self.request.user:
            raise serializers.ValidationError(
                "You don't have the access to use this submission"
            )
        
        question_id=self.kwargs.get("q_id")
        
        question_object = get_object_or_404(Question,id=question_id)
        
        if question_object.assessment != submission_object.assessment:
            raise serializers.ValidationError(
               "This question does not belong to this assessment." 
            )
        
        if submission_object.status != "started":
            raise serializers.ValidationError(
                "Submission is already completed."
            )
        
        serializer.save(submission=submission_object,question=question_object)



class AnswerEvaluateView(RetrieveAPIView,UpdateAPIView):
    
    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        IsFaculty
    ]
    
    serializer_class = EvaluateSerializer
    
    def get_queryset(self):
        return Answer.objects.filter(submission__assessment__faculty = self.request.user)
    
    
class AnswerAiEvaluateView(RetrieveAPIView,UpdateAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [IsFaculty]
    
    serializer_class = EvaluateSerializer
    
    def get_queryset(self):
        return Answer.objects.filter(submission__assessment__faculty = self.request.user)
    
    
    def perform_update(self, serializer):
        
        answer = self.get_object()
        
        question = answer.question
        
        result = evaluate_answer(question=question,answer=answer)
        
        serializer.save(mark=result.get("mark"),remark=result.get("remark"))