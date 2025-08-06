from django import forms
from .models import Asset

class AssetForm(forms.ModelForm):
    # Define your choices for the dropdowns
    WINDOWS_VERSION_CHOICES = [
        ('', 'Select OS Version'),
        ('Windows 11 Pro', 'Windows 11 Pro'),
        ('Windows 11 Home', 'Windows 11 Home'),
        ('Windows 10 Pro', 'Windows 10 Pro'),
        ('Windows 10 Home', 'Windows 10 Home'),
        ('macOS Sonoma', 'macOS Sonoma'),
        ('Linux', 'Linux'),
        ('Other', 'Other'),
    ]

    MICROSOFT_OFFICE_CHOICES = [
        ('', 'Select Office Version'),
        ('Office 365', 'Office 365'),
        ('Office 2021', 'Office 2021'),
        ('Office 2019', 'Office 2019'),
        ('None', 'None'),
    ]
    
    # 📌 Add these lines for the Department field
    DEPARTMENT_CHOICES = [
        ('', 'Select Department'),
        ('DataCore', 'DataCore'),
        ('Conference Hall', 'Conference Hall'),
        ('IT Cell', 'IT Cell'),
        ('3rd Floor Official', '3rd Floor Official'),
        ('2nd Floor Call Center', '2nd Floor Call Center'),
        ('2nd Floor Official', '2nd Floor Official'),
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5'),
        ('6', '6'),
        ('7', '7'),
    ]
    department = forms.ChoiceField(
        choices=DEPARTMENT_CHOICES,
        required=False, # Set to True if department is mandatory
    )

    # Override the model fields with ChoiceFields and their choices
    windows_version = forms.ChoiceField(
        choices=WINDOWS_VERSION_CHOICES, 
        required=False,
    )
    microsoft_office = forms.ChoiceField(
        choices=MICROSOFT_OFFICE_CHOICES, 
        required=False,
    )

    class Meta:
        model = Asset
        fields = '__all__'