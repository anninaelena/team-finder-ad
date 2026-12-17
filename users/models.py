import colorsys
from io import BytesIO

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from PIL import Image, ImageDraw, ImageFont


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email обязателен')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)


def generate_avatar(name: str) -> bytes:
    size = 200
    img = Image.new('RGB', (size, size))
    draw = ImageDraw.Draw(img)
    hue = (sum(ord(c) for c in name) % 360) / 360
    r, g, b = colorsys.hsv_to_rgb(hue, 0.35, 0.85)
    bg = (int(r * 255), int(g * 255), int(b * 255))
    draw.rectangle([0, 0, size, size], fill=bg)
    letter = (name[0] if name else '?').upper()
    font = None
    for fp in [r'C:\Windows\Fonts\arialbd.ttf', r'C:\Windows\Fonts\segoeuib.ttf',
               r'C:\Windows\Fonts\arial.ttf',
               '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
        try:
            font = ImageFont.truetype(fp, 110)
            break
        except OSError:
            continue
    if font is None:
        font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), letter, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text(((size - w) / 2 - bbox[0], (size - h) / 2 - bbox[1]), letter, fill='white', font=font)
    buf = BytesIO()
    img.save(buf, format='PNG')
    return buf.getvalue()


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True, verbose_name='Email')
    name = models.CharField(max_length=124, verbose_name='Имя')
    surname = models.CharField(max_length=124, verbose_name='Фамилия')
    avatar = models.ImageField(upload_to='avatars/', verbose_name='Аватар')
    phone = models.CharField(max_length=12, verbose_name='Телефон')
    github_url = models.URLField(blank=True, null=True, verbose_name='GitHub')
    about = models.TextField(max_length=256, blank=True, null=True, verbose_name='О себе')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    favorites = models.ManyToManyField(
        'projects.Project', blank=True,
        related_name='interested_users', verbose_name='Избранные проекты',
    )

    objects = UserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name', 'surname']

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return f'{self.surname} {self.name}'

    def save(self, *args, **kwargs):
        if not self.avatar and self.name:
            from django.core.files.base import ContentFile
            self.avatar.save(f'avatar_{self.id or self.email}.png',
                             ContentFile(generate_avatar(self.name)), save=False)
        super().save(*args, **kwargs)