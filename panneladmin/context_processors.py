def user_session(request):
    """
    Context processor untuk membuat session user bisa dipakai di semua template
    """
    return {
        'user_nama': request.session.get('user_nama', 'Guest'),
        'user_role': request.session.get('role', 'none'),
    }
