from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models import Exercise
from app.schemas import ExerciseSchema
from marshmallow import ValidationError


exercises_bp = Blueprint('exercises', __name__, url_prefix='/exercises')

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)


@exercises_bp.route('', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.order_by(Exercise.created_at.desc()).all()
    return jsonify(exercises_schema.dump(exercises))


@exercises_bp.route('/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = Exercise.query.get_or_404(id)
    return jsonify(exercise_schema.dump(exercise))


@exercises_bp.route('', methods=['POST'])
def create_exercise():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No input data provided'}), 400

        exercise = exercise_schema.load(data, session=db.session)
        db.session.add(exercise)
        db.session.commit()

        return jsonify(exercise_schema.dump(exercise)), 201
    except ValidationError as err:
        return jsonify({'error': 'Validation error', 'messages': err.messages}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@exercises_bp.route('/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get_or_404(id)
    try:
        db.session.delete(exercise)
        db.session.commit()
        return jsonify({'message': 'Exercise deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500