class Vendor:
    def __init__(self, vendor_id: int, name: str, email: str):
        self.vendor_id = vendor_id
        self.name = name
        self.email = email

class Material:
    def __init__(self, material_id: int, name: str, quantity_available: float, unit: str, vendor: Vendor):
        self.material_id = material_id
        self.name = name
        self.quantity_available = quantity_available
        self.unit = unit
        self.vendor = vendor