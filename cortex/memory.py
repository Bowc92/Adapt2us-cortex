"""Local audit store. Caller must supply authenticated tenant in a future service."""
import sqlite3
from contextlib import closing

class Audit:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS events(tenant TEXT NOT NULL, id TEXT NOT NULL, kind TEXT NOT NULL, PRIMARY KEY(tenant,id))")
    def record(self, tenant, event_id, kind):
        if not all(isinstance(x,str) and 0 < len(x) <= 128 for x in (tenant,event_id,kind)):
            raise ValueError("Invalid event")
        with closing(sqlite3.connect(self.path)) as db, db:
            result = db.execute("INSERT OR IGNORE INTO events VALUES(?,?,?)",(tenant,event_id,kind))
            return result.rowcount == 1
    def events(self, tenant):
        if not tenant:
            raise ValueError("Tenant required")
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT id,kind FROM events WHERE tenant=? ORDER BY id",(tenant,)).fetchall()
