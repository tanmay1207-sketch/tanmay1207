# Stage 5: Docker Compose

## Mini project: visitor counter

Add a `/visits` route to `quote-api` that counts visits in Redis or PostgreSQL. Put `compose.yaml` in this folder.

- 2 services: the API and the database
- The count survives `docker compose down` and `up` (use a volume)
- Passwords come from a `.env` file that is in `.gitignore`
- Only the API port is published to your laptop

## Done when

- [ ] One `docker compose up` starts everything
- [ ] The visit count keeps growing across restarts
- [ ] The database port is unreachable from your laptop, but the API still reaches it

## Explain it

- Why does the API connect to the database by service name and not `localhost`?
- What happens to your data with `down`, and with `down -v`? Why?
- Why must `.env` never be pushed to GitHub?
