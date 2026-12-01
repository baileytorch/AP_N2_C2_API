from peewee import Model, AutoField, CharField, ForeignKeyField
from modelos.user import User
from datos.conexion import conectar_db
database = conectar_db()


class BaseModel(Model):
    class Meta:
        database = database


class Geo(BaseModel):
    id = AutoField()
    title = CharField(max_length=50, null=False)
    userId = ForeignKeyField(User, backref='albums',
                             on_delete='RESTRICT', null=False)

    class Meta:
        table_name = 'albums'
