# Stage 6: Kubernetes basics on kind

## Mini project: self-healing quote API

Put your YAML files in this folder. kind cannot see images on your laptop by default: pull from GHCR, or use `kind load docker-image`.

1. Generate starter YAML with `kubectl create deployment ... --dry-run=client -o yaml`, then edit it: 3 replicas, CPU and memory limits, a liveness probe on `/health`
2. Add a Service and open the app with `kubectl port-forward`
3. Delete a pod while `curl` runs in a loop. Note what happens
4. Roll out a v2 image with a changed quote, then roll back to v1
5. Deploy a broken image tag on purpose and fix it with `kubectl describe` and `kubectl get events`

## Done when

- [ ] `kubectl apply -f .` in this folder brings the app up
- [ ] You did a rollout and a rollback, and fixed the broken deployment
- [ ] You wrote down the exact error the broken image showed

## Explain it

- What is the difference between a pod and a Deployment?
- When you deleted a pod, who created the new one, and why?
- Why do you need a Service if you already have pods?
- What did `ImagePullBackOff` mean, and how did you find it?
