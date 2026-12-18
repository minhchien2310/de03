# De 03 - Flask + MySQL CI/CD & Docker

## Cach chay local
1. Cai thu vien: `pip install -r requirements.txt`
2. Chay app: `python app.py`
3. Mo trinh duyet: `http://localhost:5000`

## Cach chay voi Docker
`docker compose up -d --build`

## Cach deploy (CI/CD)
Push code len nhanh `main` (hoac merge Pull Request vao `main`), GitHub Actions se tu dong kich hoat deploy len Render.