from app.extensions import db
from datetime import datetime
from sqlalchemy import CheckConstraint, UniqueConstraint
from sqlalchemy.orm import validates


class Workout(db.Model):
    __tablename__ = 'workouts'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    duration_minutes = db.Column(db.Integer, nullable=False)
    difficulty_level = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    workout_exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade='all, delete-orphan', lazy='dynamic')
    exercises = db.relationship('Exercise', secondary='workout_exercises', back_populates='workouts', viewonly=True)

    __table_args__ = (
        CheckConstraint('duration_minutes > 0', name='check_duration_positive'),
        CheckConstraint("difficulty_level IN ('beginner', 'intermediate', 'advanced')", name='check_difficulty_level'),
        CheckConstraint('length(name) >= 3', name='check_name_length'),
    )

    @validates('name')
    def validate_name(self, key, name):
        if not name or len(name.strip()) < 3:
            raise ValueError('Workout name must be at least 3 characters long')
        return name.strip()

    @validates('duration_minutes')
    def validate_duration(self, key, duration):
        if duration is not None and duration <= 0:
            raise ValueError('Duration must be greater than 0')
        return duration

    @validates('difficulty_level')
    def validate_difficulty(self, key, level):
        valid_levels = ['beginner', 'intermediate', 'advanced']
        if level and level.lower() not in valid_levels:
            raise ValueError(f'Difficulty level must be one of: {", ".join(valid_levels)}')
        return level.lower() if level else level

    def __repr__(self):
        return f'<Workout {self.name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'duration_minutes': self.duration_minutes,
            'difficulty_level': self.difficulty_level,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'exercise_count': self.workout_exercises.count()
        }


class Exercise(db.Model):
    __tablename__ = 'exercises'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    muscle_group = db.Column(db.String(50), nullable=False)
    equipment_needed = db.Column(db.String(100), nullable=True)
    difficulty_level = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    workout_exercises = db.relationship('WorkoutExercise', back_populates='exercise', cascade='all, delete-orphan', lazy='dynamic')
    workouts = db.relationship('Workout', secondary='workout_exercises', back_populates='exercises', viewonly=True)

    __table_args__ = (
        CheckConstraint("muscle_group IN ('chest', 'back', 'legs', 'shoulders', 'arms', 'core', 'cardio', 'full_body')", name='check_muscle_group'),
        CheckConstraint("difficulty_level IN ('beginner', 'intermediate', 'advanced')", name='check_exercise_difficulty'),
        CheckConstraint('length(name) >= 2', name='check_exercise_name_length'),
    )

    @validates('name')
    def validate_name(self, key, name):
        if not name or len(name.strip()) < 2:
            raise ValueError('Exercise name must be at least 2 characters long')
        return name.strip()

    @validates('muscle_group')
    def validate_muscle_group(self, key, group):
        valid_groups = ['chest', 'back', 'legs', 'shoulders', 'arms', 'core', 'cardio', 'full_body']
        if group and group.lower() not in valid_groups:
            raise ValueError(f'Muscle group must be one of: {", ".join(valid_groups)}')
        return group.lower() if group else group

    @validates('difficulty_level')
    def validate_difficulty(self, key, level):
        valid_levels = ['beginner', 'intermediate', 'advanced']
        if level and level.lower() not in valid_levels:
            raise ValueError(f'Difficulty level must be one of: {", ".join(valid_levels)}')
        return level.lower() if level else level

    def __repr__(self):
        return f'<Exercise {self.name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'muscle_group': self.muscle_group,
            'equipment_needed': self.equipment_needed,
            'difficulty_level': self.difficulty_level,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }


class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id', ondelete='CASCADE'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id', ondelete='CASCADE'), nullable=False)
    sets = db.Column(db.Integer, nullable=False, default=3)
    reps = db.Column(db.Integer, nullable=False, default=10)
    rest_seconds = db.Column(db.Integer, nullable=False, default=60)
    order = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    workout = db.relationship('Workout', back_populates='workout_exercises')
    exercise = db.relationship('Exercise', back_populates='workout_exercises')

    __table_args__ = (
        UniqueConstraint('workout_id', 'exercise_id', name='unique_workout_exercise'),
        CheckConstraint('sets > 0', name='check_sets_positive'),
        CheckConstraint('reps > 0', name='check_reps_positive'),
        CheckConstraint('rest_seconds >= 0', name='check_rest_non_negative'),
        CheckConstraint('"order" >= 0', name='check_order_non_negative'),
    )

    @validates('sets')
    def validate_sets(self, key, sets):
        if sets is not None and sets <= 0:
            raise ValueError('Sets must be greater than 0')
        return sets

    @validates('reps')
    def validate_reps(self, key, reps):
        if reps is not None and reps <= 0:
            raise ValueError('Reps must be greater than 0')
        return reps

    @validates('rest_seconds')
    def validate_rest(self, key, rest):
        if rest is not None and rest < 0:
            raise ValueError('Rest seconds cannot be negative')
        return rest

    @validates('order')
    def validate_order(self, key, order):
        if order is not None and order < 0:
            raise ValueError('Order cannot be negative')
        return order

    def __repr__(self):
        return f'<WorkoutExercise workout={self.workout_id} exercise={self.exercise_id}>'

    def to_dict(self):
        return {
            'id': self.id,
            'workout_id': self.workout_id,
            'exercise_id': self.exercise_id,
            'sets': self.sets,
            'reps': self.reps,
            'rest_seconds': self.rest_seconds,
            'order': self.order,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'exercise': self.exercise.to_dict() if self.exercise else None
        }