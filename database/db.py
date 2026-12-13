"""SQLite CRUD layer. البيانات بتفضل محفوظة في ملف محلي."""
import json, os, sqlite3
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = Path(os.environ.get("LOST_FOUND_DB", ROOT / "data" / "lost_found.db"))
REQUIRED = ("item_name", "category", "color", "description", "location", "report_date", "contact")

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    class ClosingConnection(sqlite3.Connection):
        def __exit__(self, exc_type, exc, tb):
            try:
                if exc_type is None: self.commit()
                else: self.rollback()
            finally: self.close()
            return False
    conn=sqlite3.connect(DB_PATH,timeout=20,factory=ClosingConnection); conn.row_factory=sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON"); return conn

def init_db():
    with connect() as c: c.executescript((ROOT/"database"/"schema.sql").read_text(encoding="utf-8"))

def validate_report(data):
    missing=[k for k in REQUIRED if not str(data.get(k,"")).strip()]
    if missing: raise ValueError("Required fields missing: " + ", ".join(missing))
    if len(str(data["item_name"]))>100: raise ValueError("Item name must be 100 characters or fewer.")
    if len(str(data["description"]))<5: raise ValueError("Description must contain at least 5 characters.")
    try: date.fromisoformat(str(data["report_date"])[:10])
    except ValueError as e: raise ValueError("Report date must use YYYY-MM-DD format.") from e
    if "@" in str(data["contact"]) and "." not in str(data["contact"]).split("@")[-1]: raise ValueError("Enter a valid contact email.")

def create_report(kind,data):
    validate_report(data); table="lost_reports" if kind=="lost" else "found_reports" if kind=="found" else None
    if table is None: raise ValueError("Report kind must be lost or found.")
    keys=["item_name","category","color","brand","description","location","report_date","serial_number","contact"]
    with connect() as c:
        try: cur=c.execute(f"INSERT INTO {table} ({','.join(keys)}) VALUES ({','.join('?' for _ in keys)})",[data.get(k,"") for k in keys])
        except sqlite3.IntegrityError as e:
            if "uq_" in str(e) or "UNIQUE constraint failed" in str(e): raise ValueError("A matching report already exists for this item, category, location, and date.") from e
            raise
        c.execute("INSERT INTO activity_logs(action,entity,entity_id,detail) VALUES(?,?,?,?)",("created",table,cur.lastrowid,data["item_name"]))
        return cur.lastrowid

def list_reports(kind=None):
    tables=[("lost","lost_reports"),("found","found_reports")] if kind is None else [(kind,"lost_reports" if kind=="lost" else "found_reports")]
    with connect() as c:
        out=[]
        for k,t in tables:
            out.extend({**dict(r),"kind":k} for r in c.execute(f"SELECT * FROM {t} ORDER BY created_at DESC,id DESC"))
        return out

def get_report(kind,report_id):
    table="lost_reports" if kind=="lost" else "found_reports"
    with connect() as c:
        row=c.execute(f"SELECT * FROM {table} WHERE id=?",(report_id,)).fetchone()
        return dict(row) if row else None

def update_report(kind,report_id,data):
    validate_report(data); table="lost_reports" if kind=="lost" else "found_reports"
    keys=["item_name","category","color","brand","description","location","report_date","serial_number","contact","status"]
    with connect() as c:
        c.execute(f"UPDATE {table} SET {','.join(k+'=?' for k in keys)} WHERE id=?",[data.get(k,"") for k in keys]+[report_id])
        c.execute("INSERT INTO activity_logs(action,entity,entity_id,detail) VALUES(?,?,?,?)",("updated",table,report_id,data["item_name"]))

def delete_report(kind,report_id):
    table="lost_reports" if kind=="lost" else "found_reports"
    with connect() as c:
        c.execute(f"DELETE FROM {table} WHERE id=?",(report_id,)); c.execute("INSERT INTO activity_logs(action,entity,entity_id) VALUES(?,?,?)",("deleted",table,report_id))

def save_match(lost_id,found_id,score,details):
    with connect() as c: c.execute("INSERT INTO matches(lost_id,found_id,score,details) VALUES(?,?,?,?) ON CONFLICT(lost_id,found_id) DO UPDATE SET score=excluded.score,details=excluded.details",(lost_id,found_id,score,json.dumps(details)))

def list_matches():
    with connect() as c: return [dict(r) for r in c.execute("SELECT * FROM matches ORDER BY score DESC")]

def create_claim(found_id,claimant,contact,proof):
    if not all(str(v).strip() for v in (claimant,contact,proof)): raise ValueError("All claim fields are required.")
    with connect() as c: return c.execute("INSERT INTO claims(found_id,claimant,contact,proof) VALUES(?,?,?,?)",(found_id,claimant,contact,proof)).lastrowid

def list_claims():
    with connect() as c: return [dict(r) for r in c.execute("SELECT c.*,f.item_name FROM claims c JOIN found_reports f ON c.found_id=f.id ORDER BY c.created_at DESC")]

def update_claim_status(claim_id,status,admin):
    if status not in {"Under Review","Approved","Rejected"}: raise ValueError("Invalid claim status.")
    if not admin: raise PermissionError("Administrator privileges are required.")
    with connect() as c: c.execute("UPDATE claims SET status=?,reviewed_by=? WHERE id=?",(status,"administrator",claim_id))

def summary():
    with connect() as c:
        return {"lost":c.execute("SELECT count(*) FROM lost_reports").fetchone()[0],"found":c.execute("SELECT count(*) FROM found_reports").fetchone()[0],"matches":c.execute("SELECT count(*) FROM matches").fetchone()[0],"returned":c.execute("SELECT count(*) FROM found_reports WHERE status='Returned'").fetchone()[0]}
