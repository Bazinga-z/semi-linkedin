from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerOrReadOnly(BasePermission):
    """
    فقط صاحب آبجکت اجازه ویرایش/حذف دارد
    بقیه فقط read
    """

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        if hasattr(obj, "owner_id"):
            return obj.owner_id == request.user.id

        if hasattr(obj, "user_id"):
            return obj.user_id == request.user.id

        return False
