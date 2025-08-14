"""
SurrealDB backend for Django

requires surrealdb python client sdk
"""

from django.db.backends.base.base import BaseDatabaseWrapper
from .operations import SurrealDBOperations
from .schema import SurrealDBSchemaEditor
from .database import SurrealDatabase


class SurrealDBCursor:
    """Custom cursor for SurrealDB."""

    def __init__(self, connection):
        self.connection = connection
        self._results = None

    def execute(self, sql, params=None):
        """Execute a query."""
        try:
            if params:
                # Handle parameter substitution if needed
                sql = sql % params

            # Try different method names that SurrealDB client might have
            if hasattr(self.connection, "query"):
                self._results = self.connection.query(sql)
            elif hasattr(self.connection, "execute"):
                self._results = self.connection.execute(sql)
            elif hasattr(self.connection, "run"):
                self._results = self.connection.run(sql)
            elif hasattr(self.connection, "send"):
                self._results = self.connection.send(sql)
            else:
                raise Exception(
                    "SurrealDB connection doesn't have query, execute, run, or send method"
                )

            return self
        except Exception as e:
            raise Exception(f"Failed to execute query: {e}")

    def fetchall(self):
        """Fetch all results."""
        if self._results:
            # Handle different result formats
            if hasattr(self._results, "result"):
                return self._results.result
            elif isinstance(self._results, (list, tuple)):
                return self._results
            else:
                return [self._results]
        return []

    def fetchone(self):
        """Fetch one result."""
        if self._results:
            if hasattr(self._results, "result"):
                return self._results.result[0] if self._results.result else None
            elif isinstance(self._results, (list, tuple)):
                return self._results[0] if self._results else None
            else:
                return self._results
        return None

    def close(self):
        """Close the cursor."""
        self._results = None


class DatabaseWrapper(BaseDatabaseWrapper):
    vendor = "surrealdb"
    display_name = "SurrealDB"
    ops_class = SurrealDBOperations
    SchemaEditorClass = SurrealDBSchemaEditor
    Database = SurrealDatabase

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    @property
    def client_class(self):
        """Lazy-load the client class."""
        from .client import SurrealDBClient

        return SurrealDBClient

    @property
    def features_class(self):
        """Lazy-load the features class."""
        from .features import SurrealDBFeatures

        return SurrealDBFeatures

    @property
    def introspection_class(self):
        """Lazy-load the introspection class."""
        from .introspection import SurrealDBIntrospection

        return SurrealDBIntrospection

    @property
    def operations_class(self):
        """Lazy-load the operations class."""
        from .operations import SurrealDBOperations

        return SurrealDBOperations

    @property
    def schema_editor_class(self):
        """Lazy-load the schema editor class."""
        from .schema import SurrealDBSchemaEditor

        return SurrealDBSchemaEditor

    @property
    def creation_class(self):
        """Lazy-load the creation class."""
        from .creation import SurrealDBCreation

        return SurrealDBCreation

    def get_connection_params(self):
        """Get connection parameters from settings."""
        try:
            settings_dict = self.settings_dict

            required_settings = ["HOST", "USER", "PASSWORD", "NAME", "NAMESPACE"]

            for setting in required_settings:
                if setting not in settings_dict:
                    raise KeyError(f"Missing required database setting: {setting}")

            params = {
                "host": settings_dict.get("HOST", "localhost:8000"),
                "user": settings_dict.get("USER", ""),
                "password": settings_dict.get("PASSWORD", ""),
                "database": settings_dict.get("NAME", ""),
                "namespace": settings_dict.get("NAMESPACE", ""),
            }
            return params
        except KeyError as e:
            raise Exception(f"Missing required database setting: {e}")

    def get_new_connection(self, conn_params):
        """Create a new connection to SurrealDB."""
        try:
            from surrealdb import Surreal

            surreal_conn = Surreal(conn_params["host"])
            if conn_params["user"] and conn_params["password"]:
                # The signin method might take different parameters
                # Try different calling patterns
                try:
                    # Try the old way first
                    surreal_conn.signin(
                        {
                            "username": conn_params["user"],
                            "password": conn_params["password"],
                        }
                    )
                except TypeError:
                    # Try with keyword arguments
                    surreal_conn.signin(
                        username=conn_params["user"], password=conn_params["password"]
                    )
                except Exception:
                    # Try with a single credentials dict
                    surreal_conn.signin(
                        {
                            "username": conn_params["user"],
                            "password": conn_params["password"],
                        }
                    )

            surreal_conn.use(conn_params["namespace"], conn_params["database"])

            # Debug: check what methods are available on the connection
            print(
                f"Available methods on SurrealDB connection: {[m for m in dir(surreal_conn) if not m.startswith('_')]}"
            )

            return surreal_conn
        except ImportError:
            raise Exception(
                "SurrealDB Python client not installed. Install with: pip install surrealdb"
            )
        except Exception as e:
            raise Exception(f"Failed to connect to SurrealDB: {e}")

    def init_connection_state(self):
        """Initialize connection state."""
        pass

    def connect(self):
        """Connect to the database."""
        if self.connection is None:
            conn_params = self.get_connection_params()
            self.connection = self.get_new_connection(conn_params)
            self.init_connection_state()

    def create_cursor(self, name=None):
        """Create a cursor for executing queries."""
        if self.connection is None:
            self.connect()
        return SurrealDBCursor(self.connection)

    def ensure_connection(self):
        if self.connection is None:
            self.connect()

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection = None

    def is_usable(self):
        """Check if the connection is usable."""
        try:
            # Try to execute a simple query to check connection
            if hasattr(self.connection, "query"):
                self.connection.query("SELECT 1")
            elif hasattr(self.connection, "execute"):
                self.connection.execute("SELECT 1")
            elif hasattr(self.connection, "run"):
                self.connection.run("SELECT 1")
            elif hasattr(self.connection, "send"):
                self.connection.send("SELECT 1")
            else:
                return False
            return True
        except Exception:
            return False

    def is_usable_thread(self):
        """Check if the connection is usable in the current thread."""
        return self.is_usable()

    def _rollback(self):
        """Rollback the current transaction."""
        # SurrealDB might not support traditional rollbacks
        # This is a placeholder for now
        pass

    def _commit(self):
        """Commit the current transaction."""
        # SurrealDB might not support traditional commits
        # This is a placeholder for now
        pass

    def _savepoint(self, sid):
        """Create a savepoint."""
        # SurrealDB might not support traditional savepoints
        # This is a placeholder for now
        pass

    def _savepoint_rollback(self, sid):
        """Rollback to a savepoint."""
        # SurrealDB might not support traditional savepoints
        # This is a placeholder for now
        pass

    def _savepoint_commit(self, sid):
        """Commit a savepoint."""
        # SurrealDB might not support traditional savepoints
        # This is a placeholder for now
        pass

    def _set_autocommit(self, autocommit):
        """Set autocommit mode."""
        # SurrealDB might not support traditional autocommit
        # This is a placeholder for now
        pass
