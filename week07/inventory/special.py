from .mixins import AuditMixin, WarehouseMixin
from .discount import DiscountedProduct
 
 
class SpecialProduct(AuditMixin, WarehouseMixin,
                 	DiscountedProduct):
	pass
