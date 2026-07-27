from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models import Workout, Exercise, WorkoutExercise
from app.schemas import WorkoutExerciseSchema
from marshmallow import ValidationError


workout_exercises_bp = Blueprint('workout_exercises', __name__)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)


@workout_exercises_bp.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    workout = Workout.query.get_or_404(workout_id)
    exercise = Exercise.query.get_or_404(exercise_id)

    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No input data provided'}), 400

        data['workout_id'] = workout_id
        data['exercise_id'] = exercise_id

        workout_exercise = workout_exercise_schema.load(data, session=db.session)
        db.session.add(workout_exercise)
        db.session.commit()

        return jsonify(workout_exercise_schema.dump(workout_exercise)), 201
    except ValidationError as err:
        return jsonify({'error': 'Validation error', 'messages': err.messages}), 400
    except Exception as e:
        db.session.rollback()
        if 'unique_workout_exercise' in str(e).lower() or 'duplicate' in str(e).lower():
            return jsonify({'error': 'Exercise already exists in this workout'}), 409
        return jsonify({'error': str(e)}), 500


@workout_exercises_bp.route('/workouts/<int:workout_id>/workout_exercises', methods=['GET'])
def get_workout_exercises(workout_id):
    workout = Workout.query.get_or_404(workout_id)
    exercises = workout.workout_exercises.order_by(WorkoutExercise.order).all()
    return jsonify(workout_exercises_schema.dump(exercises))