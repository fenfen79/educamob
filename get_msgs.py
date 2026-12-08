from supabase.client import create_client
import os
from dotenv import load_dotenv

load_dotenv("server.env")
supabase = create_client(os.getenv('SUPABASE_URL'), os.getenv('SUPABASE_KEY'))

res = supabase.table('messages').select('*').order('created_at', desc=True).limit(5).execute()
for row in reversed(res.data):
    print(f"[{row['created_at']}] [{row['role'].upper()}] {row['content']}")
