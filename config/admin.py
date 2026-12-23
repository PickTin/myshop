from django.contrib import admin


MODEL_ORDER = {'Product': 1, 'Category': 2, 'Review': 3}

class MyShopAdminSite(admin.AdminSite):
    def get_app_list(self, request):
        apps = super().get_app_list(request, None)
        apps.sort(key=lambda app: app['app_label'] != 'catalog')
        for app in apps:
            app['models'].sort(key=lambda model: MODEL_ORDER.get(model['object_name'], 99))
        return apps