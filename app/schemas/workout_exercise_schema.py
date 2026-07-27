from app.extensions import ma
from app.models import WorkoutExercise, Workout, Exercise
from app.schemas.workout_schema import WorkoutSchema
from app.schemas.exercise_schema import ExerciseSchema
from marshmallow import validate, validates, ValidationError


class WorkoutExerciseSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = WorkoutExercise
        load_instance = True
        include_fk = True
        include_relationships = True

    id = ma.auto_field(dump_only=True)
    created_at = ma.auto_field(dump_only=True)

    sets = ma.auto_field(required=True, validate=validate.Range(min=1))
    reps = ma.auto_field(required=True, validate=validate.Range(min=1))
    rest_seconds = ma.auto_field(required=True, validate=validate.Range(min=0))
    order = ma.auto_field(required=True, validate=validate.Range(min=0))

    workout = ma.Nested(WorkoutSchema, only=('id', 'name'), dump_only=True)
    exercise = ma.Nested(ExerciseSchema, only=('id', 'name', 'muscle_group'), dump_only=True)

    @validates('workout_id')
    def validate_workout_exists(self, value):
        if not Workout.query.get(value):
            raise ValidationError('Workout not found')
        return value

    @validates('exercise_id')
    def validate_exercise_exists(self, value):
        if not Exercise.query.get(value):
            raise ValidationError('Exercise not found')
        return value