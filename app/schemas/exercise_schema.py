from app.extensions import ma
from app.models import Exercise
from marshmallow import validate, validates, ValidationError


class ExerciseSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Exercise
        load_instance = True
        include_fk = True
        include_relationships = True

    id = ma.auto_field(dump_only=True)
    created_at = ma.auto_field(dump_only=True)
    updated_at = ma.auto_field(dump_only=True)

    name = ma.auto_field(required=True, validate=[validate.Length(min=2, max=100)])
    description = ma.auto_field(allow_none=True)
    muscle_group = ma.auto_field(required=True, validate=validate.OneOf([
        'chest', 'back', 'legs', 'shoulders', 'arms', 'core', 'cardio', 'full_body'
    ]))
    equipment_needed = ma.auto_field(allow_none=True)
    difficulty_level = ma.auto_field(required=True, validate=validate.OneOf(['beginner', 'intermediate', 'advanced']))

    workout_exercises = ma.Nested('WorkoutExerciseSchema', many=True, exclude=('exercise',), dump_only=True)

    @validates('name')
    def validate_name_unique(self, value):
        existing = Exercise.query.filter(Exercise.name == value.strip())
        if hasattr(self, 'instance') and self.instance:
            existing = existing.filter(Exercise.id != self.instance.id)
        if existing.first():
            raise ValidationError('Exercise with this name already exists')
        return value.strip()