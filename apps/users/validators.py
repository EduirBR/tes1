import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _


class PasswordStrengthValidator:
    def validate(self, password, user=None):
        if not re.search(r'[A-Z]', password):
            raise ValidationError(
                _('La contraseña debe contener al menos una mayúscula.'),
                code='password_no_upper',
            )
        if not re.search(r'[a-z]', password):
            raise ValidationError(
                _('La contraseña debe contener al menos una minúscula.'),
                code='password_no_lower',
            )
        if not re.search(r'[0-9]', password):
            raise ValidationError(
                _('La contraseña debe contener al menos un número.'),
                code='password_no_digit',
            )
        if not re.search(r'[.,;:@?!#$_\-=+*]', password):
            raise ValidationError(
                _('La contraseña debe contener al menos un carácter especial (.,;:@?!#$_-=+*).'),
                code='password_no_special',
            )

    def get_help_text(self):
        return _(
            'La contraseña debe contener al menos una mayúscula, una minúscula, '
            'un número, un carácter especial (.,;:@?!#$_-=+*) y al menos 8 caracteres.'
        )
