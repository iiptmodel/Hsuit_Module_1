import psycopg2
from psycopg2.extras import RealDictCursor
from psycopg2 import OperationalError

# --- DATABASE CONFIG ---
# ⚠️ UPDATE THIS with your actual Postgres password/username
DB_CONFIG = {
    "dbname": "medibot",
    "user": "postgres",
    "password": "root",
    "host": "localhost",
    "port": "5432"
}

def get_connection():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except OperationalError as e:
        print(f"❌ DB Operational Error (Check Credentials/Server): {e}")
        return None
    except Exception as e:
        print(f"❌ Unexpected DB Error: {e}")
        return None

def init_db():
    conn = get_connection()
    if not conn:
        print("❌ Failed to init DB: No connection.")
        return

    try:
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id SERIAL PRIMARY KEY,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        ''')
        conn.commit()
        print("✅ Database initialized successfully.")
    except Exception as e:
        print(f"❌ Error creating table: {e}")
        conn.rollback()
    finally:
        conn.close()

def save_message(role, content):
    conn = get_connection()
    if not conn:
        print("❌ Failed to save message: No connection.")
        return

    try:
        cur = conn.cursor()
        cur.execute("INSERT INTO messages (role, content) VALUES (%s, %s)", (role, content))
        conn.commit()
    except Exception as e:
        print(f"❌ Error inserting message: {e}")
        conn.rollback()
    finally:
        conn.close()

def get_chat_history(limit=None):
    """
    Fetches chat history. 
    If limit is None, fetches the FULL history.
    """
    conn = get_connection()
    data = []
    
    if not conn:
        print("❌ Failed to get history: No connection.")
        return data

    try:
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        if limit:
            cur.execute("SELECT role, content FROM messages ORDER BY id DESC LIMIT %s", (limit,))
        else:
            # No limit: Fetch everything
            cur.execute("SELECT role, content FROM messages ORDER BY id DESC")
            
        rows = cur.fetchall()
        # Reverse to show oldest -> newest (correct order for LLM context)
        data = [dict(row) for row in rows][::-1]
    except Exception as e:
        print(f"❌ Error fetching history: {e}")
    finally:
        conn.close()
        
    return data

def clear_db():
    conn = get_connection()
    if not conn:
        return

    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM messages")
        conn.commit()
        print("✅ Database cleared.")
    except Exception as e:
        print(f"❌ Error clearing DB: {e}")
        conn.rollback()
    finally:
        conn.close()