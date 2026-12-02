class AuditMixin:
    def describe(self):
        return "[AUDIT] " + super().describe()
 
 
class WarehouseMixin:
    def describe(self):
        return "[WAREHOUSE] " + super().describe()
