from rest_framework_simplejwt.tokens import RefreshToken, AccessToken

def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    refresh['registration_no'] = user.registration_no
    refresh['username'] = user.username

    access = refresh.access_token
    access['registration_no'] = user.registration_no
    return {
        'refresh': str(refresh),
        'access': str(access)
    }


