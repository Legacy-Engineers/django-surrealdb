from django.db.backends.base.introspection import BaseDatabaseIntrospection
from django.db.backends.base.introspection import TableInfo

import logging
import traceback

logger = logging.getLogger(__name__)


class SurrealDBIntrospection(BaseDatabaseIntrospection):
    def get_table_list(self, cursor):
        """
        Returns a list of TableInfo objects for all tables in the current DB.
        """
        try:
            # Execute the SurrealDB metadata query
            db_info: dict = cursor.execute(
                "INFO FOR DB"
            )  # This database info is a dicr

            tables = db_info._results.get("tables", {})

            return [TableInfo(table, "t") for table in tables]

        except Exception as e:
            print(f"Error in get_table_list: {e}")
            print("db_info: ", db_info._results)
            print(traceback.format_exc())
            return []

    def get_table_names(self, cursor):
        """Return a list of table names in the current database."""
        # SurrealDB doesn't have traditional tables like SQL databases
        # Return empty list for now
        return []

    def get_sequences(self, cursor, table_name, table_fields=()):
        """Return a list of sequences for the given table."""
        # SurrealDB doesn't use traditional sequences like SQL databases
        return []

    def get_key_columns(self, cursor, table_name):
        """Return a list of (column_name, referenced_table_name, referenced_column_name) tuples."""
        # For now, return empty list as SurrealDB handles relationships differently
        return []

    def get_constraints(self, cursor, table_name):
        """Retrieve any constraints or keys (unique, pk, fk, check, index) across one or more columns."""
        # For now, return empty dict as SurrealDB handles constraints differently
        return {}

    def get_indexes(self, cursor, table_name):
        """Get indexes on the table."""
        # For now, return empty list as SurrealDB handles indexes differently
        return []

    def get_primary_key_column(self, cursor, table_name):
        """Return the name of the primary key column for the given table."""
        # For now, return None as SurrealDB handles primary keys differently
        return None

    def get_table_description(self, cursor, table_name):
        """Return a description of the table with the DB-API cursor.description interface."""
        # For now, return empty list as SurrealDB handles table descriptions differently
        return []
