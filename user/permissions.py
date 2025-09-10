# from rest_framework.permissions import BasePermission

# class IsRecycler(BasePermission):
#     message = "Only users with recycler role can access this."

#     def has_permission(self, request, view):
#         return request.user.is_authenticated and request.user.role_choice == 'recycler'

# class IsProducer(BasePermission):
#     message = "Only users with producer role can access this."

#     def has_permission(self, request, view):
#         return request.user.is_authenticated and request.user.role_choice == 'producer'

# class IsBuyer(BasePermission):
#     message = "Only users with buyer role can access this."

#     def has_permission(self, request, view):
#         return request.user.is_authenticated and request.user.role_choice == 'buyer'
    

# from rest_framework.permissions import BasePermission, SAFE_METHODS

# class ReviewPermission(BasePermission):

#     def has_permission(self, request, view):
#         user = request.user
#         if not user or not user.is_authenticated:
#             return False
        
#         if user.is_staff:
#             return True

#         # Assuming your user model uses 'role_choice' instead of 'role'
#         if user.role_choice == 'buyer':  # buyer/customer creates reviews
#             if view.action in ['create', 'list', 'retrieve']:
#                 return True
#             return False

#         if user.role_choice == 'producer':
#             # Producer can only read reviews, no create or edit
#             return request.method in SAFE_METHODS
        
#         return False

#     def has_object_permission(self, request, view, obj):
#         user = request.user

#         if user.is_staff:
#             return True

#         if user.role_choice == 'buyer':
#             # Buyers can only act on their own reviews
#             return obj.buyer == user

#         if user.role_choice == 'producer':
#             # producers can read reviews related to themselves (the producer/ producer)
#             return obj.producer == user and request.method in SAFE_METHODS

#         return False