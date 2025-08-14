from django.db.backends.base.schema import BaseDatabaseSchemaEditor


class SurrealDBSchemaEditor(BaseDatabaseSchemaEditor):
    """Schema editor for SurrealDB."""

    sql_create_table = None
    sql_delete_table = None

    def create_model(self, model):
        """Create a new model table."""
        # For now, just pass through to parent
        # SurrealDB doesn't need traditional table creation like SQL databases
        pass

    def delete_model(self, model):
        """Delete a model table."""
        # For now, just pass through to parent
        pass

    def add_field(self, model, field):
        """Add a field to a model."""
        # For now, just pass through to parent
        pass

    def remove_field(self, model, field):
        """Remove a field from a model."""
        # For now, just pass through to parent
        pass

    def alter_field(self, model, old_field, new_field, strict=False):
        """Alter a field from one type to another."""
        # For now, just pass through to parent
        pass

    def alter_unique_together(self, model, old_unique_together, new_unique_together):
        """Deal with a model changing its unique_together."""
        # For now, just pass through to parent
        pass

    def alter_index_together(self, model, old_index_together, new_index_together):
        """Deal with a model changing its index_together."""
        # For now, just pass through to parent
        pass

    def alter_db_table(self, model, old_db_table, new_db_table):
        """Rename the table a model points to."""
        # For now, just pass through to parent
        pass

    def alter_db_tablespace(self, model, old_db_tablespace, new_db_tablespace):
        """Move a model's table between tablespaces."""
        # For now, just pass through to parent
        pass
