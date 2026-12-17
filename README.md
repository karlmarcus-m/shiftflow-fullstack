# ShiftFlow

ShiftFlow is a web app for managing work shifts. Add a shift with a date, start and end times, and optional notes. Edit or delete it from the shift list. Shifts are stored in PostgreSQL and stay available after a page refresh.

![ShiftFlow dashboard showing the shift form and upcoming shifts](docs/shiftflow-dashboard.png)

## Run locally

Install Docker Desktop or Docker Engine with Docker Compose v2. Then run:

```bash
git clone https://github.com/karlmarcus-m/shiftflow-fullstack.git
cd shiftflow-fullstack
cp .env.example .env
docker compose up --build -d
```

In Windows PowerShell, use `Copy-Item .env.example .env` in place of `cp`.

- Open the [ShiftFlow dashboard](http://localhost:3000).
- Add a shift with a start time of 08:00 and an end time of 16:00. Refresh the page to confirm it was saved.
- Explore the API in [Swagger UI](http://localhost:8000/docs) or check [backend health](http://localhost:8000/health).

Run `docker compose down` to stop the stack. The PostgreSQL volume keeps your shifts between runs.

## API tests

With the stack running, execute the tests inside the backend container:

```bash
docker compose exec backend python -m unittest discover -s tests -v
```

The tests use a temporary SQLite database. They verify that a valid shift can be created and read back and that an end time at or before the start time is rejected.

## Stack

- **Frontend** — React, TypeScript, and Vite. Nginx serves the built app and forwards API requests.
- **Backend** — FastAPI, Pydantic, and SQLAlchemy.
- **Database** — PostgreSQL.
- **Local setup** — Docker Compose runs all three services.
