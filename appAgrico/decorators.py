from django.shortcuts import redirect

def user_required(user_type):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if "user_type" not in request.session or request.session["user_type"] != user_type:
                return redirect("login")  
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator