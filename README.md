# Flask SQLAlchemy Workout Application Backend

A RESTful API for managing workouts and exercises built with Flask, SQLAlchemy, and Marshmallow.

## Features

- **Workouts**: Create, read, and delete workouts with name, description, duration, and difficulty level
- **Exercises**: Create, read, and delete exercises with muscle group, equipment, and difficulty
- **Workout-Exercise Association**: Add exercises to workouts with sets, reps, rest time, and order
- **Validations**: Table constraints, model validations, and schema validations at multiple levels
- **Relationships**: Many-to-many relationship between Workouts and Exercises through WorkoutExercise join table

## Tech Stack

- **Flask 3.0** - Web framework
- **SQLAlchemy 3.1** - ORM
- **Flask-Migrate 4.0** - Database migrations
- **Flask-Marshmallow 0.15** - Serialization/Deserialization
- **Marshmallow-SQLAlchemy 0.29** - Auto schema generation
- **SQLite** - Database (development)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Flask-SQLAlchemy-Workout-Application-Backend
```

2. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

5. Seed the database with sample data:
```bash
python seed.py
```

6. Run the application:
```bash
python app.py
```

The server will start on `http://localhost:5555`

## API Endpoints

### Workouts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workouts` | List all workouts |
| GET | `/workouts/<id>` | Get a single workout with exercises |
| POST | `/workouts` | Create a new workout |
| DELETE | `/workouts/<id>` | Delete a workout |

### Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/exercises` | List all exercises |
| GET | `/exercises/<id>` | Get a single exercise with workouts |
| POST | `/exercises` | Create a new exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |

### Workout Exercises (Association)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add exercise to workout |

## Request/Response Examples

### Create Workout
```bash
POST /workouts
Content-Type: application/json

{
  "name": "Morning Cardio",
  "description": "Light cardio to start the day",
  "duration_minutes": 30,
  "difficulty_level": "beginner"
}
```

### Create Exercise
```bash
POST /exercises
Content-Type: application/json

{
  "name": "Burpees",
  "description": "Full body exercise",
  "muscle_group": "full_body",
  "equipment_needed": "None",
  "difficulty_level": "advanced"
}
```

### Add Exercise to Workout
```bash
POST /workouts/1/exercises/2/workout_exercises
Content-Type: application/json

{
  "sets": 3,
  "reps": 10,
  "rest_seconds": 60,
  "order": 0
}
```

## Validation Rules

### Table Constraints (Database Level)
- Workout: name length ≥ 3, duration > 0, difficulty in (beginner, intermediate, advanced)
- Exercise: name length ≥ 2, muscle_group in valid list, difficulty in valid list
- WorkoutExercise: unique workout-exercise pair, sets > 0, reps > 0, rest ≥ 0, order ≥ 0

### Model Validations (Python Level)
- Workout: name ≥ 3 chars, duration > 0, valid difficulty
- Exercise: name ≥ 2 chars, valid muscle group, valid difficulty
- WorkoutExercise: sets > 0, reps > 0, rest ≥ 0, order ≥ 0

### Schema Validations (Marshmallow)
- Workout: name unique, length 3-100, duration ≥ 1, valid difficulty
- Exercise: name unique, length 2-100, valid muscle group, valid difficulty
- WorkoutExercise: sets ≥ 1, reps ≥ 1, rest ≥ 0, order ≥ 0, workout_id exists, exercise_id exists

## Data Models

### Workout
- `id` (Integer, PK)
- `name` (String, unique, not null)
- `description` (Text, nullable)
- `duration_minutes` (Integer, not null)
- `difficulty_level` (String, not null: beginner/intermediate/advanced)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Exercise
- `id` (Integer, PK)
- `name` (String, unique, not null)
- `description` (Text, nullable)
- `muscle_group` (String, not null: chest/back/legs/shoulders/arms/core/cardio/full_body)
- `equipment_needed` (String, nullable)
- `difficulty_level` (String, not null: beginner/intermediate/advanced)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### WorkoutExercise (Join Table)
- `id` (Integer, PK)
- `workout_id` (Integer, FK, not null)
- `exercise_id` (Integer, FK, not null)
- `sets` (Integer, not null, default 3)
- `reps` (Integer, not null, default 10)
- `rest_seconds` (Integer, not null, default 60)
- `order` (Integer, not null, default 0)
- `created_at` (DateTime)

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── extensions.py
│   ├── models/
│   │   └── __init__.py
│   ├── schemas/
│   │   └── __init__.py
│   └── routes/
│       ├── __init__.py
│       ├── workouts.py
│       ├── exercises.py
│       └── workout_exercises.py
├── config.py
├── app.py
├── seed.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Running Tests

```bash
# Run with pytest (if tests are added)
pytest

# Or run the Flask shell to test manually
flask shell
```

## Git Workflow

```bash
# Create feature branch
git checkout -b feature/new-feature

# Make changes and commit
git add .
git commit -m "feat: add new feature"

# Push and create PR
git push origin feature/new-feature
```

## License

MIT License