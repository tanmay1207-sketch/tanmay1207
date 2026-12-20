# Final project: your portfolio, shipped like a real product

A personal portfolio site with a live visitor counter, run the way companies run their apps.

## Parts

- Frontend: your portfolio page, served by Nginx in a container
- Backend: the visitor counter from Stage 5
- Database: Redis or PostgreSQL

## Requirements

- [ ] All three parts run together with `docker compose up`
- [ ] The same app runs on kind with Deployments and Services, 2+ replicas for the API
- [ ] Every push to `main` tests, builds and pushes images to GHCR
- [ ] The app runs on a cloud VM and opens from any phone
- [ ] A README with an architecture diagram and setup steps a stranger could follow
- [ ] `LEARNINGS.md` has at least 10 real problems you solved

## Prove it

Record a 3-minute video or do a live demo: push a small text change, show the pipeline run, and show the change live on the cloud VM. Then delete one pod on kind and show the app keeps working.

## Go further (optional)

- A domain name and HTTPS
- Terraform to create the VM instead of clicking
- Prometheus and Grafana to watch visitor traffic

## Links

- Live site:
- Demo video:
