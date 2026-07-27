from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models import Workout, WorkoutExercise
from app.schemas import WorkoutSchema
from marshmallow import ValidationError


workouts_bp = Blueprint('workouts', __name__)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)


@workouts_bp.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.order_by(Workout.created_at.desc()).all()
    return jsonify(workouts_schema.dump(workouts))


@workouts_bp.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = Workout.query.get_or_404(id)
    return jsonify(workout_schema.dump(workout))


@workouts_bp.route('/workouts', methods=['POST'])
def create_workout():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No input data provided'}), 400

        workout = workout_schema.load(data, session=db.session)
        db.session.add(workout)
        db.session.commit()

        return jsonify(workout_schema.dump(workout)), 201
    except ValidationError as err:
        return jsonify({'error': 'Validation error', 'messages': err.messages}), 400
    except Exception as e:
        db.session.rollback()
        if 'unique' in str(e).lower() or 'duplicate' in str(e).lower():
            return jsonify({'error': 'Workout with this name already exists'}), 409
        return jsonify({'error': str(e)}), 500


@workouts_bp.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get_or_404(id)
    try:
        db.session.delete(workout)
        db.session.commit()
        return jsonify({'message': 'Workout deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500