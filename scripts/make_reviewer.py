"""Usage: python -m scripts.make_reviewer you@example.com"""
import sys
from app import models
from app.database import SessionLocal

if len(sys.argv) != 2:
    sys.exit(__doc__)
with SessionLocal() as db:
    user = db.query(models.User).filter_by(email=sys.argv[1].lower()).first()
    if not user:
        sys.exit("No account with this e-mail. Register first.")
    user.role = "reviewer"
    db.commit()
    print("Done: the account is now a reviewer.")
