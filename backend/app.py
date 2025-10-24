import os
from flask import Flask, request, jsonify
from flask_migrate import Migrate
from flask_cors import CORS
from dotenv import load_dotenv
from models import db, Issue

load_dotenv()

app = Flask(__name__)
CORS(app)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
migrate = Migrate(app, db)

# --- API ROUTES ---

@app.route('/api/issues', methods=['GET'])
def get_issues():
    """This route sends all issues from the database to the mobile app."""
    issues = Issue.query.order_by(Issue.created_at.desc()).all()
    return jsonify([issue.to_dict() for issue in issues])

@app.route('/api/issues', methods=['POST'])
def create_issue():
    """This route receives a new issue report from the mobile app."""
    try:
        data = request.form
        image_url = "https://placehold.co/600x400/EEE/31343C?text=Issue+Image"
        
        latitude = data.get('latitude')
        longitude = data.get('longitude')
        title = data.get('title')
        description = data.get('description')
        # UPDATED: Get the new 'category' field from the request
        category = data.get('category')
        
        # UPDATED: Add category to the validation check
        if not all([latitude, longitude, title, description, category]):
            return jsonify({'error': 'Missing required fields'}), 400

        point = f'SRID=4236;POINT({longitude} {latitude})'

        new_issue = Issue(
            title=title,
            description=description,
            location=point,
            image_url=image_url,
            category=category, # UPDATED: Save the category to the database
        )
        
        db.session.add(new_issue)
        db.session.commit()

        print(f"SUCCESS: New issue '{title}' in category '{category}' created and saved.")
        return jsonify(new_issue.to_dict()), 201

    except Exception as e:
        print(f"ERROR: Could not create issue. {e}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

if __name__ == '_main_':
    app.run(debug=True)