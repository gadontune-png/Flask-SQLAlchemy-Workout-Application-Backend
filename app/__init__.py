from flask import Flask, jsonify
from config import Config
from app.extensions import db, ma, migrate
from app.routes.workouts import workouts_bp
from app.routes.exercises import exercises_bp
from app.routes.workout_exercises import workout_exercises_bp


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    ma.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(workouts_bp)
    app.register_blueprint(exercises_bp)
    app.register_blueprint(workout_exercises_bp)

    @app.route('/')
    def index():
        return {
            'name': 'Workout API',
            'version': '1.0.0',
            'endpoints': {
                'workouts': {
                    'list': 'GET /workouts',
                    'get': 'GET /workouts/<id>',
                    'create': 'POST /workouts',
                    'delete': 'DELETE /workouts/<id>'
                },
                'exercises': {
                    'list': 'GET /exercises',
                    'get': 'GET /exercises/<id>',
                    'create': 'POST /exercises',
                    'delete': 'DELETE /exercises/<id>'
                },
                'workout_exercises': {
                    'add': 'POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises',
                    'list': 'GET /workouts/<workout_id>/workout_exercises'
                }
            }
        }

    @app.route('/health')
    def health():
        return {'status': 'healthy'}

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'error': 'Resource not found'}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({'error': 'Internal server error'}), 500

    return app