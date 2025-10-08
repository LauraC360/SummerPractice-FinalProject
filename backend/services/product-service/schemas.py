# schemas.py
from marshmallow import Schema, fields, validate

class ProductCreateSchema(Schema):
    name = fields.String(required=True, validate=validate.Length(min=1))
    description = fields.String(required=False, allow_none=True)
    price = fields.Float(required=True)
    stock = fields.Integer(required=False, missing=0)

class ProductUpdateSchema(Schema):
    name = fields.String(required=False)
    description = fields.String(required=False, allow_none=True)
    price = fields.Float(required=False)
    stock = fields.Integer(required=False)

class ProductOutSchema(Schema):
    id = fields.Int()
    name = fields.Str()
    description = fields.Str(allow_none=True)
    price = fields.Float()
    stock = fields.Int()
    created_at = fields.DateTime()
    updated_at = fields.DateTime()