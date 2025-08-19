from oauth2_provider.models import AccessToken, RefreshToken, Application
from django.utils import timezone
from django.contrib.auth import get_user_model
from datetime import timedelta
import uuid


def create_oauth_tokens(user, application_name="RideBooking App"):
    """
    Create OAuth access and refresh tokens for a user
    
    Args:
        user: ridebooking User instance
        application_name: Name of the OAuth application
        
    Returns:
        tuple: (access_token, refresh_token)
    """
    # Get the correct user model (ib_users.UserAccount)
    UserAccount = get_user_model()
    
    # Get or create UserAccount for OAuth purposes with the same user_id
    user_account, created = UserAccount.objects.get_or_create(
        user_id=user.user_id,  # Use the same user_id from ridebooking User
        defaults={
            'username': user.email,
            'email': user.email,
            'first_name': user.name.split()[0] if user.name else '',
            'last_name': ' '.join(user.name.split()[1:]) if user.name and len(user.name.split()) > 1 else '',
            'is_active': True
        }
    )
    
    # If UserAccount already exists but with different details, update it
    if not created:
        user_account.username = user.email
        user_account.email = user.email
        user_account.first_name = user.name.split()[0] if user.name else ''
        user_account.last_name = ' '.join(user.name.split()[1:]) if user.name and len(user.name.split()) > 1 else ''
        user_account.save()
    
    # Get or create OAuth application
    application, created = Application.objects.get_or_create(
        name=application_name,
        defaults={
            'client_type': Application.CLIENT_CONFIDENTIAL,
            'authorization_grant_type': Application.GRANT_PASSWORD,
            'user': user_account
        }
    )
    
    # If application already exists but with different user, update it
    if not created and application.user != user_account:
        application.user = user_account
        application.save()
    
    # Generate OAuth access token
    access_token = AccessToken.objects.create(
        user=user_account,
        application=application,
        expires=timezone.now() + timedelta(hours=1),  # 1 hour expiry
        token=str(uuid.uuid4()),
        scope='read write'
    )
    
    # Generate OAuth refresh token
    refresh_token = RefreshToken.objects.create(
        user=user_account,
        application=application,
        token=str(uuid.uuid4()),
        access_token=access_token
    )
    
    return access_token, refresh_token


def refresh_oauth_token(refresh_token_string):
    """
    Refresh OAuth token using refresh token
    
    Args:
        refresh_token_string: Refresh token string
        
    Returns:
        tuple: (access_token, refresh_token) or None if invalid
    """
    try:
        refresh_token = RefreshToken.objects.get(token=refresh_token_string)
        
        # Check if refresh token is expired
        if refresh_token.access_token.expires < timezone.now():
            return None
        
        # Create new access token
        new_access_token = AccessToken.objects.create(
            user=refresh_token.user,
            application=refresh_token.application,
            expires=timezone.now() + timedelta(hours=1),
            token=str(uuid.uuid4()),
            scope=refresh_token.access_token.scope
        )
        
        # Create new refresh token
        new_refresh_token = RefreshToken.objects.create(
            user=refresh_token.user,
            application=refresh_token.application,
            token=str(uuid.uuid4()),
            access_token=new_access_token
        )
        
        # Delete old tokens
        refresh_token.access_token.delete()
        refresh_token.delete()
        
        return new_access_token, new_refresh_token
        
    except RefreshToken.DoesNotExist:
        return None


def validate_access_token(token_string):
    """
    Validate an OAuth access token
    
    Args:
        token_string: The access token string
        
    Returns:
        AccessToken instance or None if invalid
    """
    try:
        access_token = AccessToken.objects.get(token=token_string)
        
        # Check if token is expired
        if access_token.expires < timezone.now():
            return None
            
        return access_token
        
    except AccessToken.DoesNotExist:
        return None


def revoke_user_tokens(user):
    """
    Revoke all tokens for a user
    
    Args:
        user: User instance
    """
    # Revoke all access tokens
    AccessToken.objects.filter(user=user).delete()
    
    # Revoke all refresh tokens
    RefreshToken.objects.filter(user=user).delete() 