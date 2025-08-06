# inventory/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordResetForm
from django.contrib import messages
from django.db.models import Q
from django.http import FileResponse, HttpResponse 
from django.conf import settings
import os
import csv
from .models import Asset
from .forms import AssetForm
from datetime import datetime
from django.template.loader import render_to_string
from weasyprint import HTML, CSS
import pandas as pd
from django.db import IntegrityError

# --------- Authentication Views ---------
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def password_reset_view(request):
    if request.method == 'POST':
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            messages.success(request, 'Password reset link sent to your email.')
            return redirect('login')
    else:
        form = PasswordResetForm()
    return render(request, 'password_reset.html', {'form': form})

# --------- Core Pages ---------
@login_required
def homepage(request):
    recent_assets = Asset.objects.order_by('-created_at')[:4]
    context = {
        'recent_assets': recent_assets,
        'username': request.user.username
    }
    return render(request, 'homepage.html', context)

@login_required
def dashboard(request):
    recent_assets = Asset.objects.order_by('-created_at')[:4]
    context = {
        'recent_assets': recent_assets,
        'username': request.user.username
    }
    return render(request, 'homepage.html', context)

@login_required
def asset_list(request):
    assets = Asset.objects.all()
    return render(request, 'asset_list.html', {'assets': assets})

@login_required
def asset_add(request):
    if request.method == 'POST':
        form = AssetForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Asset added successfully!')
            return redirect('asset_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = AssetForm()
    return render(request, 'asset_add.html', {'form': form})

@login_required
def asset_edit(request, asset_id):
    asset = get_object_or_404(Asset, id=asset_id)
    if request.method == 'POST':
        form = AssetForm(request.POST, request.FILES, instance=asset)
        if form.is_valid():
            if request.POST.get('remove_invoice_image'):
                if asset.invoice_image:
                    asset.invoice_image.delete(save=False)
                    asset.invoice_image = None
            
            form.save()
            
            messages.success(request, f'Asset "{asset.asset_tag}" updated successfully!')
            return redirect('asset_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = AssetForm(instance=asset)
    return render(request, 'asset_edit.html', {'form': form, 'asset': asset})

@login_required
def asset_detail(request, asset_id):
    asset = get_object_or_404(Asset, id=asset_id)
    return render(request, 'asset_detail.html', {'asset': asset})

@login_required
def search_assets(request):
    query = request.GET.get('q', '')
    department_filter = request.GET.get('department_filter', '')
    search_category = request.GET.get('search_category', 'all_fields') 

    assets = Asset.objects.all()

    if department_filter and department_filter != 'all_departments':
        assets = assets.filter(allotted_to__icontains=department_filter)

    if query:
        if search_category == 'all_fields':
            assets = assets.filter(
                Q(sn_no__icontains=query) |
                Q(asset_tag__icontains=query) |
                Q(computer_name__icontains=query) |
                Q(pc_serial_no__icontains=query) |
                Q(system_model_no__icontains=query) |
                Q(processor__icontains=query) |
                Q(ram__icontains=query) |
                Q(hdd_ssd__icontains=query) |
                Q(mac_address__icontains=query) |
                Q(ip_address__icontains=query) |
                Q(subnet__icontains=query) |
                Q(gateway__icontains=query) |
                Q(windows_version__icontains=query) |
                Q(license_no__icontains=query) |
                Q(microsoft_office__icontains=query) |
                Q(ms_office_license__icontains=query) |
                Q(allotted_to__icontains=query) |
                Q(contact_no__icontains=query)
            )
        else:
            filter_kwargs = {f"{search_category}__icontains": query}
            assets = assets.filter(**filter_kwargs)

    context = {
        'assets': assets,
        'query': query,
        'department_filter': department_filter,
        'search_category': search_category,
    }
    return render(request, 'search.html', context)


@login_required
def search_results_view(request):
    """
    Handles the search query and renders the search results page.
    This view is accessed when the search form from search.html is submitted.
    """
    query = request.GET.get('q', '')
    department_filter = request.GET.get('department_filter', '')
    search_category = request.GET.get('search_category', 'all_fields')

    assets = Asset.objects.all()

    if department_filter and department_filter != 'all_departments':
        assets = assets.filter(allotted_to__icontains=department_filter)

    if query:
        if search_category == 'all_fields':
            assets = assets.filter(
                Q(sn_no__icontains=query) |
                Q(asset_tag__icontains=query) |
                Q(computer_name__icontains=query) |
                Q(pc_serial_no__icontains=query) |
                Q(system_model_no__icontains=query) |
                Q(processor__icontains=query) |
                Q(ram__icontains=query) |
                Q(hdd_ssd__icontains=query) |
                Q(mac_address__icontains=query) |
                Q(ip_address__icontains=query) |
                Q(subnet__icontains=query) |
                Q(gateway__icontains=query) |
                Q(windows_version__icontains=query) |
                Q(license_no__icontains=query) |
                Q(microsoft_office__icontains=query) |
                Q(ms_office_license__icontains=query) |
                Q(allotted_to__icontains=query) |
                Q(contact_no__icontains=query)
            )
        else:
            filter_kwargs = {f"{search_category}__icontains": query}
            assets = assets.filter(**filter_kwargs)

    context = {
        'assets': assets,
        'query': query,
        'department_filter': department_filter,
        'search_category': search_category,
    }
    return render(request, 'search_results.html', context) # <--- This must render search_results.html




@login_required
def bulk_upload(request):
    if request.method == 'POST':
        if 'asset_file' in request.FILES:
            uploaded_file = request.FILES['asset_file']
            file_extension = uploaded_file.name.split('.')[-1].lower()
            
            try:
                if file_extension == 'csv':
                    df = pd.read_csv(uploaded_file)
                elif file_extension in ['xlsx', 'xls']:
                    df = pd.read_excel(uploaded_file)
                else:
                    messages.error(request, 'Invalid file format. Please upload a CSV or Excel file.')
                    return redirect('bulk_upload')

                df.columns = [col.strip().replace(' ', '_').lower() for col in df.columns]

                for _, row in df.iterrows():
                    asset_data = {
                        'sn_no': row.get('sn_no', None),
                        'department': row.get('department', None),
                        'asset_tag': row.get('asset_tag', None),
                        'computer_name': row.get('computer_name', None),
                        'pc_serial_no': row.get('pc_serial_no', None),
                        'system_model_no': row.get('system_model_no', None),
                        'processor': row.get('processor', None),
                        'ram': row.get('ram', None),
                        'hdd_ssd': row.get('hdd/ssd', None),
                        'mac_address': row.get('mac_address', None),
                        'ip_address': row.get('ip_address', None),
                        'subnet': row.get('subnet', None),
                        'gateway': row.get('gateway', None),
                        'windows_version': row.get('windows_version', None),
                        'license_no': row.get('license_no', None),
                        'microsoft_office': row.get('microsoft_office', None),
                        'ms_office_license': row.get('ms_office_license', None),
                        'allotted_to': row.get('allotted_to', None),
                        'contact_no': row.get('contact_no', None),
                    }
                    
                    Asset.objects.create(**asset_data)
                
                messages.success(request, 'Bulk upload completed successfully!')
                return redirect('asset_list')

            except IntegrityError as e:
                messages.error(request, f'Bulk upload failed due to a database error: {e}. Check for duplicate primary keys or other data constraints.')
                return redirect('bulk_upload')
            except Exception as e:
                messages.error(request, f'An unexpected error occurred during the bulk upload: {e}')
                return redirect('bulk_upload')
        else:
            messages.error(request, 'No file was uploaded.')
            return redirect('bulk_upload')
            
    return render(request, 'bulk_upload.html')

@login_required
def invoice_view(request):
    return render(request, 'invoice_view.html')

@login_required
def settings_view(request):
    return render(request, 'settings.html')


@login_required
def export_form_view(request):
    return render(request, 'export.html')

@login_required
def export_data(request):
    if request.method == 'POST':
        export_format = request.POST.get('export_format')
        
        allotted_to = request.POST.get('filter_allotted_to')
        start_date_str = request.POST.get('filter_start_date')
        end_date_str = request.POST.get('filter_end_date')

        assets = Asset.objects.all()

        if allotted_to:
            assets = assets.filter(allotted_to__icontains=allotted_to)

        if start_date_str:
            try:
                start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
                assets = assets.filter(created_at__gte=start_date)
            except ValueError:
                messages.error(request, 'Invalid start date format.')
                return redirect('export_form_view')

        if end_date_str:
            try:
                end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
                assets = assets.filter(created_at__lte=end_date)
            except ValueError:
                messages.error(request, 'Invalid end date format.')
                return redirect('export_form_view')

        export_dir = os.path.join(settings.MEDIA_ROOT, 'exports')
        os.makedirs(export_dir, exist_ok=True)

        if export_format == 'csv':
            filename = 'exported_assets.csv'
            file_path = os.path.join(export_dir, filename)

            fieldnames = [
                'SN NO', 'DEPARTMENT', 'ASSET TAG', 'COMPUTER NAME', 'PC SERIAL NO', 
                'SYSTEM MODEL NO', 'PROCESSOR', 'RAM', 'HDD/SSD', 
                'MAC ADDRESS', 'IP ADDRESS', 'SUBNET', 'GATEWAY',
                'WINDOWS VERSION', 'LICENCE NO', 'MICROSOFT OFFICE',
                'MICROSOFT OFFICE LICENCE', 'ALLOTTED TO', 'contact no',
                'invoice no.'
            ]
            
            with open(file_path, 'w', newline='') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for asset in assets:
                    writer.writerow({
                        'SN NO': asset.sn_no,
                        'DEPARTMENT': asset.department,
                        'ASSET TAG': asset.asset_tag,
                        'COMPUTER NAME': asset.computer_name,
                        'PC SERIAL NO': asset.pc_serial_no,
                        'SYSTEM MODEL NO': asset.system_model_no,
                        'PROCESSOR': asset.processor,
                        'RAM': asset.ram,
                        'HDD/SSD': asset.hdd_ssd,
                        'MAC ADDRESS': asset.mac_address,
                        'IP ADDRESS': asset.ip_address,
                        'SUBNET': asset.subnet,
                        'GATEWAY': asset.gateway,
                        'WINDOWS VERSION': asset.windows_version,
                        'LICENCE NO': asset.license_no,
                        'MICROSOFT OFFICE': asset.microsoft_office,
                        'MICROSOFT OFFICE LICENCE': asset.ms_office_license,
                        'ALLOTTED TO': asset.allotted_to,
                        'contact no': asset.contact_no,
                        'invoice no.': asset.invoice_image.name if asset.invoice_image else '',
                    })
            
            return redirect('export_success', filename=filename)
            
        elif export_format == 'pdf':
            assets_with_urls = []
            for asset in assets:
                if asset.invoice_image:
                    absolute_url = request.build_absolute_uri(asset.invoice_image.url)
                    asset.invoice_absolute_url = absolute_url
                else:
                    asset.invoice_absolute_url = None
                assets_with_urls.append(asset)

            context = {
                'assets': assets_with_urls,
                'allotted_to': allotted_to,
                'start_date': start_date_str,
                'end_date': end_date_str,
            }
            
            html_string = render_to_string('pdf_template.html', context)
            
            pdf_file = HTML(string=html_string).write_pdf()

            response = HttpResponse(pdf_file, content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="exported_assets_{datetime.now().strftime("%Y%m%d%H%M%S")}.pdf"'
            
            return response

    return redirect('export_form_view')

@login_required
def export_success_view(request, filename):
    return render(request, 'export_success.html', {'filename': filename})

@login_required
def download_exported_file(request, filename):
    file_path = os.path.join(settings.MEDIA_ROOT, 'exports', filename)

    if os.path.exists(file_path):
        response = FileResponse(open(file_path, 'rb'), as_attachment=True, filename=filename)
        messages.success(request, f"Your file '{filename}' is being downloaded.")
        return response
    else:
        messages.error(request, 'File not found. It may have been deleted.')
        return redirect('export_success', filename=filename)

def error_404_view(request, exception):
    return render(request, '404.html', status=404)

def error_500_view(request):
    return render(request, '500.html', status=500)

def empty_view(request):
    return render(request, 'empty.html')