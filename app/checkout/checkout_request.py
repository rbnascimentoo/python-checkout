from pydantic import BaseModel

class PaymentMethodRequest(BaseModel):
    type: str
    card_number: str
    card_expiry: str
    card_cvv: str

class ShippingAddressRequest(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str
    country: str

class ItemRequest(BaseModel):
    product_id: str
    quantity: int
    price: float

class CheckoutRequest(BaseModel):
    items: list[ItemRequest]
    payment_method: PaymentMethodRequest
    customer_email: str

