# Records Management Platform

## Setup
### Backend

```sh cd server
cp .env.example .env
docker compose up -d --build
docker compose exec api alembic upgrade head
docker compose exec -T db psql -U postgres -d records_management_db < mock_data.sql
```

API: http://localhost:8000

### Frontend

```sh cd client
cp .env.example .env
npm install
npm run dev
```

App: http://localhost:5173