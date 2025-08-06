# inventory/models.py
from django.db import models
from django.utils import timezone

class Asset(models.Model):
    # Core fields

    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # New fields based on your list
    sn_no = models.CharField("SN No", max_length=100, null=True,blank=True)
    department = models.CharField("Department", max_length=100, blank=True)
    asset_tag = models.CharField("Asset Tag", max_length=100, blank=True, null=True, unique=True)
    computer_name = models.CharField("Computer Name", max_length=100,null=True, blank=True)
    pc_serial_no = models.CharField("PC Serial No", max_length=100, blank=True, null=True,unique=True)
    system_model_no = models.CharField("System Model No", max_length=100, null=True,blank=True)
    processor = models.CharField("Processor", max_length=100,null=True, blank=True)
    ram = models.CharField("RAM", max_length=50, null=True,blank=True)
    hdd_ssd = models.CharField("HDD/SSD", max_length=100, null=True,blank=True)
    mac_address = models.CharField("MAC Address", max_length=100,null=True, blank=True)
    ip_address = models.CharField("IP Address", max_length=100,null=True, blank=True)
    subnet = models.CharField("Subnet", max_length=100,null=True, blank=True)
    gateway = models.CharField("Gateway", max_length=100,null=True, blank=True)
    windows_version = models.CharField("Windows Version", max_length=100,null=True, blank=True)
    license_no = models.CharField("License No", max_length=100,null=True, blank=True)
    microsoft_office = models.CharField("Microsoft Office", max_length=100, null=True,blank=True)
    ms_office_license = models.CharField("MS Office License", max_length=100, null=True,blank=True)
    allotted_to = models.CharField("Allotted To", max_length=100,null=True, blank=True)
    contact_no = models.CharField("Contact No", max_length=15, null=True,blank=True)
    
    invoice_image = models.ImageField("Invoice Image", upload_to='invoices/', null=True, blank=True)

def __str__(self):
    return self.asset_tag or "Unnamed Asset"
