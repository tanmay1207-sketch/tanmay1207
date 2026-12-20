# Quote API

A tiny API you use from Stage 4 to the final project.

| Route | Returns |
| --- | --- |
| `/` | A random quote as JSON |
| `/health` | `OK` |

Run it without Docker first:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python app.py
```

Then `curl localhost:8080` in another terminal. Run tests with `pytest`.

The port comes from the `PORT` environment variable (default 8080).
