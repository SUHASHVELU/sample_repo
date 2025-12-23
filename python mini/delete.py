from your_app_file import db, User  # Replace 'your_app_file' with your actual app filename (without .py)
from sqlalchemy import create_engine

# Delete user
email_to_delete = 'suhashvelu03@gmail.com'
user = User.query.filter_by(email=email_to_delete).first()

if user:
    db.session.delete(user)
    db.session.commit()
    print(f"Deleted user with email: {email_to_delete}")
else:
    print("No user found with that email.")
