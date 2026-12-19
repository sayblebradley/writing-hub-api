# Writing Hub API

Backend API project using Flask.

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Environment variables

1. Copy the example env file:

   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and fill in the required values for your local setup.
## Migrations

1. Initialize the migration directory (first time only):

   ```bash
   flask db init
   ```

2. Generate a migration after model changes:

   ```bash
   flask db migrate -m "describe changes"
   ```

3. Apply migrations to the database:

   ```bash
   flask db upgrade
   ```
