import os
import tempfile

# Isolated database and a throwaway key, set before the app is imported.
os.environ["DATABASE_URL"] = f"sqlite:///{tempfile.mkdtemp()}/test.db"
os.environ["SECRET_KEY"] = "test-only-key-" + "x" * 40
