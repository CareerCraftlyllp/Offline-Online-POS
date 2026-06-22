import sys
import os
from pathlib import Path

# Add parent directory to path so we can import the backend package
sys.path.insert(0, str(Path(__file__).parent.parent))

# Provide fallback environment variables in case they are missing during Vercel's build phase
if 'MONGO_URL' not in os.environ:
    os.environ['MONGO_URL'] = 'mongodb://localhost:27017'
if 'DB_NAME' not in os.environ:
    os.environ['DB_NAME'] = 'pos'
if 'JWT_SECRET' not in os.environ:
    os.environ['JWT_SECRET'] = 'supersecret123'
if 'ADMIN_EMAIL' not in os.environ:
    os.environ['ADMIN_EMAIL'] = 'admin@pos.com'
if 'ADMIN_PASSWORD' not in os.environ:
    os.environ['ADMIN_PASSWORD'] = 'admin123'

from backend.server import app
