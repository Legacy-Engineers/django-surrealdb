from django.db.backends.base.creation import BaseDatabaseCreation


class SurrealDBCreation(BaseDatabaseCreation):
    """Database creation operations for SurrealDB."""

    def create_test_db(
        self, verbosity=1, autoclobber=False, serialize=True, keepdb=False
    ):
        """Create a test database."""
        # For SurrealDB, we might not need traditional test database creation
        # since it's a document database
        return self._create_test_db(verbosity, autoclobber, keepdb)

    def _create_test_db(self, verbosity, autoclobber, keepdb=False):
        """Create a test database."""
        # For SurrealDB, we might not need traditional test database creation
        # since it's a document database
        # Get the database name from the connection settings
        return self.connection.settings_dict.get("DATABASE", "test")

    def destroy_test_db(self, old_database_name=None, verbosity=1, keepdb=False):
        """Destroy a test database."""
        # For SurrealDB, we might not need traditional test database destruction
        pass

    def get_test_db_clone_settings(self, suffix):
        """Get the database settings for a test database clone."""
        # For SurrealDB, we might not need traditional test database cloning
        return {}

    def clone_test_db(self, suffix, verbosity=1, autoclobber=False, keepdb=False):
        """Clone a test database."""
        # For SurrealDB, we might not need traditional test database cloning
        pass
