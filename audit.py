"""Records important activities performed in the application."""


from datetime import datetime
from storage import StorageManager


class AuditManager:

    def __init__(self):
        self.storage = StorageManager()

    def log_activity(self, action, details):

        logs = self.storage.load_audit_logs()

        log_entry = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "action": action,
            "details": details
        }

        logs.append(log_entry)

        self.storage.save_audit_logs(logs)

    def get_all_logs(self):
        return self.storage.load_audit_logs()