from django.db.backends.base.base import DatabaseErrorWrapper, DatabaseError


class SurrealDatabase(DatabaseErrorWrapper, DatabaseError):
    pass
