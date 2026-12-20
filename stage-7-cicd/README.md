# Stage 7: CI/CD with GitHub Actions

## Mini project: auto-build pipeline

GitHub only runs workflows from `.github/workflows/` at the root of the repo, so your files go there, not in this folder.

- On every pull request: run the `quote-api` tests (add at least 1 more test to `test_app.py`)
- On every push to `main`: build the image and push it to GHCR
- Tag each image with the commit ID (`github.sha`), not just `latest`
- Turn on branch protection so a PR with failing tests cannot be merged

## Done when

- [ ] A PR with a broken test shows a red cross and cannot be merged
- [ ] Merging to `main` creates a new image in GHCR tagged with the commit ID
- [ ] The main README shows a green pipeline badge

## Explain it

- What triggers each of your workflows?
- Where does your workflow get permission to push to GHCR?
- Why tag images with the commit ID instead of `latest`?
