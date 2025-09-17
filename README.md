# Chatterbox Lab

A Flask API backend for a React chat application.

## Setup

1. Install dependencies:
```bash
pipenv install
pipenv shell
```

2. Navigate to server directory:
```bash
cd server
```

3. Initialize database:
```bash
flask db init
flask db revision --autogenerate -m'Create messages table'
flask db upgrade
```

4. Seed database:
```bash
python seed.py
```

5. Run the server:
```bash
python app.py
```

## API Endpoints

- `GET /messages` - Get all messages ordered by created_at
- `POST /messages` - Create a new message
- `PATCH /messages/<id>` - Update message body
- `DELETE /messages/<id>` - Delete a message

## Message Model

- `id`: Integer (Primary Key)
- `body`: String (Required)
- `username`: String (Required)  
- `created_at`: DateTime (Auto-generated)
- `updated_at`: DateTime (Auto-updated)