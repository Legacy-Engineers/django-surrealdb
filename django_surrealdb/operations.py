from django.db.backends.base.operations import BaseDatabaseOperations


class SurrealDBOperations(BaseDatabaseOperations):
    def quote_name(self, name):
        return f'"{name}"'

    def date_extract_sql(self, lookup_type, field_name):
        return f"EXTRACT({lookup_type} FROM {field_name})"

    def max_name_length(self):
        """Return the maximum length of table and column names."""
        # SurrealDB doesn't have strict limits like some SQL databases
        return 64

    def sql_flush(self, style, tables, *, reset_sequences=False, allow_cascade=False):
        """Generate SQL to flush all tables."""
        # For SurrealDB, we might not need traditional table flushing
        return []

    def sequence_reset_sql(self, style, model_list):
        """Generate SQL to reset sequences."""
        # SurrealDB doesn't use traditional sequences
        return []

    def start_transaction_sql(self):
        """Generate SQL to start a transaction."""
        # SurrealDB might not support traditional transactions
        return "BEGIN"

    def end_transaction_sql(self, success=True):
        """Generate SQL to end a transaction."""
        # SurrealDB might not support traditional transactions
        return "COMMIT" if success else "ROLLBACK"
