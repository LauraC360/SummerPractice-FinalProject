# schemas.py
from marshmallow import Schema, fields, validate

class OrderItemSchema(Schema):
    product_id = fields.Int(required=True)
    qty = fields.Int(required=True, validate=validate.Range(min=1))
    price = fields.Float(required=False)

class OrderCreateSchema(Schema):
    user_email = fields.Email(required=True)
    items = fields.List(fields.Nested(OrderItemSchema), required=True, validate=validate.Length(min=1))