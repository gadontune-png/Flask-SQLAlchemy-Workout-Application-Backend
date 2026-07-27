from app.extensions import ma
from app.models import Workout
from marshmallow import validate, validates, ValidationError


class WorkoutSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Workout
        load_instance = True
        include_fk = True
        include_relationships = True

    id = ma.auto_field(dump_only=True)
    created_at = ma.auto_field(dump_only=True)
    updated_at = ma.auto_field(dump_only=True)
    exercise_count = ma.Method('get_exercise_count', dump_only=True)

    name = ma.auto_field(required=True, validate=[validate.Length(min=3, max=100)])
    description = ma.auto_field(allow_none=True)
    duration_minutes = ma.auto_field(required=True, validate=validate.Range(min=1))
    difficulty_level = ma.auto_field(required=True, validate=validate.OneOf(['beginner', 'intermediate', 'advanced']))

    workout_exercises = ma.Nested('WorkoutExerciseSchema', many=True, exclude=('workout',), dump_only=True)

    @validates('name')
    def validate_name_unique(self, value):
        existing = Workout.query.filter(Workout.name == value.strip())
        if hasattr(self, 'instance') and self.instance:
            existing = existing.filter(Workout.id != self.instance.id)
        if existing.first():
            raise ValidationError('Workout with this name already exists')
        return value.strip()

    def get_exercise_count(self, obj):
        return obj.workout_exercises.count()