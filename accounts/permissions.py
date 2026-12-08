from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.faculty == request.user 
    
    
class IsFaculty(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "faculty"
    
    
class IsSubmissionOwner(BasePermission):

    def has_object_permission(self, request, view, obj):

        return obj.student == request.user