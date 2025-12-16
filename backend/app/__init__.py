"""
Application Factory
===================
Flask application initialization
"""

from flask import Flask
from flask_cors import CORS
from config import Config


def create_app(config_class=Config):
    """
    Create and configure Flask application
    
    Args:
        config_class: Configuration class
        
    Returns:
        Configured Flask app
    """
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    CORS(app, 
         origins=app.config['CORS_ORIGINS'],
         supports_credentials=True,  # Enable session cookies
         allow_headers=['Content-Type', 'Authorization'],
         expose_headers=['Content-Type'])
    
    # Register blueprints
    from app.api import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Root endpoint
    @app.route('/')
    def index():
        return {
            'success': True,
            'message': 'Social Network Mining API - CSV Upload Edition',
            'version': '2.0.0',
            'description': 'Upload CSV files to analyze work handover networks',
            'api_docs': '/api/'
        }
    
    # Health check endpoint
    @app.route('/health')
    def health():
        return {
            'status': 'healthy',
            'message': 'API is running',
            'version': '2.0.0'
        }
    
    return app
