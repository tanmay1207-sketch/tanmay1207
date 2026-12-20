# Stage 4: Docker

## Mini project: containerize the quote API

Write `quote-api/Dockerfile` yourself, line by line.

- Image under 150 MB (hint: a slim or alpine base image, and a `.dockerignore`)
- The app runs as a non-root user inside the container
- Push the image to GitHub Container Registry (GHCR)

## Done when

- [ ] `docker run -p 8080:8080 ghcr.io/<you>/quote-api` works on a friend's laptop
- [ ] `docker images` shows it under 150 MB
- [ ] `docker exec <id> whoami` does not print `root`

## Explain it

- What is the difference between an image and a container?
- What does each line of your Dockerfile do?
- Why did changing one line of code rebuild fast (or slow)? What would you reorder?
- What does `-p 8080:8080` actually connect?
