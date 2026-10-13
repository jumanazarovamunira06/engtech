import os
import django

# DJANGO_SETTINGS_MODULE ni 'project.settings' ga o'zgartiramiz
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()
username = os.environ.get('DJANGO_SUPERUSER_USERNAME')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', '')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')

if username and password:
    user, created = User.objects.get_or_create(username=username, defaults={'email': email})
    user.set_password(password)
    user.is_staff = True
    user.is_superuser = True
    user.save()
    if created:
        print(f"Superuser '{username}' muvaffaqiyatli yaratildi.")
    else:
        print(f"Superuser '{username}' paroli va huquqlari yangilandi.")