from django.contrib.admin.apps import AdminConfig

class MyShopAdminConfig(AdminConfig):
    default_site = "config.admin.MyShopAdminSite"
    