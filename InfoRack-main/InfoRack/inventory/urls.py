from django.urls import path, include
from django.contrib import admin
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('asset-list/', views.asset_list, name='asset_list'),
    path('asset-add/', views.asset_add, name='asset_add'),
    path('asset-edit/<int:asset_id>/', views.asset_edit, name='asset_edit'),
    path('asset-detail/<int:asset_id>/', views.asset_detail, name='asset_detail'),
    path('bulk-upload/', views.bulk_upload, name='bulk_upload'),
    path('invoice-view/<int:invoice_id>/', views.invoice_view, name='invoice_view'),
    path('settings/', views.settings_view, name='settings'),
    path('password-reset/', views.password_reset_view, name='password_reset'),
    path('empty/', views.empty_view, name='empty'),

    # This is the correct and only search path
    path('search/', views.search_assets, name='search_assets'),
    path('search-results/', views.search_results_view, name='search_results'),
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),

    path('export/', views.export_form_view, name='export_form'),
    path('export/submit/', views.export_data, name='export_data'),
    path('export/success/<str:filename>/', views.export_success_view, name='export_success'),
    path('export/download/<str:filename>/', views.download_exported_file, name='download_exported_file'),
]