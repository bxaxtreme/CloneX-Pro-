# CLONEX PRO — Python-first website reconstruction

A modular starter for authorized public-reference inspection, screenshot metadata analysis,
structured design specifications, HTML/CSS/JS generation, project management and ZIP export.

## Run
```bash
cp .env.example .env
docker compose up --build
```
Frontend: http://localhost:3000 · Python API: http://localhost:8000 · API docs: /docs

Backend local:
```bash
cd backend
python -m venv .venv
# activate environment
pip install -e ".[dev]"
uvicorn clonex.main:app --reload --app-dir src
```
Frontend local: `cd frontend && npm install && npm run dev`

## Security
Set a strong JWT secret. Use HTTPS, a WAF/CDN, outbound network filtering, isolated browser
and preview workers, monitoring, backups, and dependency scanning before public deployment.
URL inspection blocks private/reserved destinations and validates redirects, but infrastructure
egress filtering is still required to defend against DNS rebinding and network-level attacks.
Only inspect websites you are authorized to reference. No access-control or CAPTCHA bypass.

## Performance
The architecture favors bounded inspection, compact design specs, caching hooks, and background
job records. A 10–20 second first pass is a target for simple pages under favorable conditions,
not a guarantee. Complex pages, slow hosts, AI inference, and queue load can take longer.

## Current capability boundary
Working foundation: Python FastAPI API, MongoDB repositories, auth primitives/routes, owner-scoped
projects, request rate limit middleware, security headers, public URL DOM inspection, screenshot
dimension/palette analysis, HTML generator, file validation, and ZIP export.
Not complete: production-grade AI vision/OCR, Playwright sandbox, Celery worker deployment,
React/Next.js/Vue generators, isolated live preview, CDN provisioning, S3, and full visual diff.
