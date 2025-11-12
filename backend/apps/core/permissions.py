from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsStaff(BasePermission):
    """
    Allow access only to authenticated staff users.
    """

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)


class IsStaffOrReadOnly(BasePermission):
    """
    Allow read operations for any request but restrict write operations to staff users.
    """

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)

