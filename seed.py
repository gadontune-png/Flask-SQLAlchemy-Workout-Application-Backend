#!/usr/bin/env python3

from app import create_app
from app.extensions import db
from app.models import Workout, Exercise, WorkoutExercise
from datetime import datetime

app = create_app()

with app.app_context():
    print("Dropping all tables...")
    db.drop_all()

    print("Creating all tables...")
    db.create_all()

    print("Seeding exercises...")
    exercises = [
        Exercise(
            name="Push-ups",
            description="Classic bodyweight chest exercise",
            muscle_group="chest",
            equipment_needed="None",
            difficulty_level="beginner"
        ),
        Exercise(
            name="Pull-ups",
            description="Upper body pulling exercise",
            muscle_group="back",
            equipment_needed="Pull-up bar",
            difficulty_level="intermediate"
        ),
        Exercise(
            name="Squats",
            description="Fundamental lower body exercise",
            muscle_group="legs",
            equipment_needed="None",
            difficulty_level="beginner"
        ),
        Exercise(
            name="Deadlifts",
            description="Full body posterior chain exercise",
            muscle_group="full_body",
            equipment_needed="Barbell",
            difficulty_level="advanced"
        ),
        Exercise(
            name="Plank",
            description="Core stability exercise",
            muscle_group="core",
            equipment_needed="None",
            difficulty_level="beginner"
        ),
        Exercise(
            name="Overhead Press",
            description="Shoulder pressing movement",
            muscle_group="shoulders",
            equipment_needed="Dumbbells or Barbell",
            difficulty_level="intermediate"
        ),
        Exercise(
            name="Lunges",
            description="Unilateral leg exercise",
            muscle_group="legs",
            equipment_needed="None",
            difficulty_level="beginner"
        ),
        Exercise(
            name="Bench Press",
            description="Horizontal pressing movement",
            muscle_group="chest",
            equipment_needed="Barbell and Bench",
            difficulty_level="intermediate"
        ),
    ]

    for exercise in exercises:
        db.session.add(exercise)
    db.session.commit()
    print(f"Created {len(exercises)} exercises")

    print("Seeding workouts...")
    workouts = [
        Workout(
            name="Upper Body Strength",
            description="Focus on chest, back, and shoulders",
            duration_minutes=45,
            difficulty_level="intermediate"
        ),
        Workout(
            name="Lower Body Power",
            description="Legs and glutes focused workout",
            duration_minutes=40,
            difficulty_level="intermediate"
        ),
        Workout(
            name="Full Body Beginner",
            description="Complete workout for beginners",
            duration_minutes=30,
            difficulty_level="beginner"
        ),
        Workout(
            name="Core & Cardio",
            description="Abs and cardiovascular conditioning",
            duration_minutes=25,
            difficulty_level="beginner"
        ),
    ]

    for workout in workouts:
        db.session.add(workout)
    db.session.commit()
    print(f"Created {len(workouts)} workouts")

    print("Seeding workout exercises...")
    pushups = Exercise.query.filter_by(name="Push-ups").first()
    pullups = Exercise.query.filter_by(name="Pull-ups").first()
    squats = Exercise.query.filter_by(name="Squats").first()
    deadlifts = Exercise.query.filter_by(name="Deadlifts").first()
    plank = Exercise.query.filter_by(name="Plank").first()
    overhead = Exercise.query.filter_by(name="Overhead Press").first()
    lunges = Exercise.query.filter_by(name="Lunges").first()
    bench = Exercise.query.filter_by(name="Bench Press").first()

    upper_body = Workout.query.filter_by(name="Upper Body Strength").first()
    lower_body = Workout.query.filter_by(name="Lower Body Power").first()
    full_body = Workout.query.filter_by(name="Full Body Beginner").first()
    core_cardio = Workout.query.filter_by(name="Core & Cardio").first()

    workout_exercises = [
        WorkoutExercise(workout_id=upper_body.id, exercise_id=pushups.id, sets=4, reps=12, rest_seconds=90, order=0),
        WorkoutExercise(workout_id=upper_body.id, exercise_id=pullups.id, sets=3, reps=8, rest_seconds=120, order=1),
        WorkoutExercise(workout_id=upper_body.id, exercise_id=overhead.id, sets=3, reps=10, rest_seconds=90, order=2),
        WorkoutExercise(workout_id=upper_body.id, exercise_id=bench.id, sets=4, reps=8, rest_seconds=120, order=3),

        WorkoutExercise(workout_id=lower_body.id, exercise_id=squats.id, sets=4, reps=10, rest_seconds=120, order=0),
        WorkoutExercise(workout_id=lower_body.id, exercise_id=deadlifts.id, sets=3, reps=6, rest_seconds=180, order=1),
        WorkoutExercise(workout_id=lower_body.id, exercise_id=lunges.id, sets=3, reps=12, rest_seconds=90, order=2),

        WorkoutExercise(workout_id=full_body.id, exercise_id=pushups.id, sets=3, reps=10, rest_seconds=60, order=0),
        WorkoutExercise(workout_id=full_body.id, exercise_id=squats.id, sets=3, reps=12, rest_seconds=60, order=1),
        WorkoutExercise(workout_id=full_body.id, exercise_id=plank.id, sets=3, reps=1, rest_seconds=60, order=2),

        WorkoutExercise(workout_id=core_cardio.id, exercise_id=plank.id, sets=4, reps=1, rest_seconds=45, order=0),
        WorkoutExercise(workout_id=core_cardio.id, exercise_id=squats.id, sets=3, reps=15, rest_seconds=60, order=1),
        WorkoutExercise(workout_id=core_cardio.id, exercise_id=pushups.id, sets=3, reps=12, rest_seconds=60, order=2),
    ]

    for we in workout_exercises:
        db.session.add(we)
    db.session.commit()
    print(f"Created {len(workout_exercises)} workout exercises")

    print("\nSeeding complete!")
    print(f"Total exercises: {Exercise.query.count()}")
    print(f"Total workouts: {Workout.query.count()}")
    print(f"Total workout_exercises: {WorkoutExercise.query.count()}")