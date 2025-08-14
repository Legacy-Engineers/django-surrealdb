import signal

from django.db.backends.base.client import BaseDatabaseClient


class SurrealDBClient(BaseDatabaseClient):
    executable_name = "surreal"

    def runshell(self, parameters):
        signal_handler = signal.getsignal(signal.SIGINT)
        try:
            self.connection.run(parameters)
        except Exception as e:
            raise e
        finally:
            signal.signal(signal.SIGINT, signal_handler)
    
    def runshell_db(self, parameters):
        """Run a command in the database shell."""
        # For now, just call the main runshell method
        return self.runshell(parameters)
