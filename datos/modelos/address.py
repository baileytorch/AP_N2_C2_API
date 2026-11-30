from peewee import Model,SQL,AutoField,CharField,IntegerField,DateField,ForeignKeyField
from datos.conexion import conectar_db
database = conectar_db()

class BaseModel(Model):
    class Meta:
        database = database

class Address(BaseModel):
    pass