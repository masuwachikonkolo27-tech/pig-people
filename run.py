import os
from app import create_app, db
from app.models import User

app = create_app()

# Create tables and default admin
with app.app_context():
    db.create_all()

    if not User.query.filter_by(username="admin").first():
        admin = User(
            name="System Admin",
            username="admin",
            password="admin123",
            role="admin"
        )
        db.session.add(admin)
        db.session.commit()

if __name__ == "__main__":
    # For local development only
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)