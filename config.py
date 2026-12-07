import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ['SECRET_KEY']

    DATABASE = os.path.join(
        os.path.abspath(os.path.dirname(__file__)),
        'campus_connect.db'
    )

    UPLOAD_FOLDER = os.path.join(
        os.path.abspath(os.path.dirname(__file__)),
        'static',
        'uploads'
    )

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

    ADMIN_SECRET_KEY = os.environ['ADMIN_SECRET_KEY']