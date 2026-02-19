# SkillSwap & Alumni Connect Platform

## Overview
- Full-stack platform connecting students and alumni via skills and mentorship
- ML-powered matching with cosine similarity, KNN, and logistic regression
- Clean, modular, responsive UI; Flask backend; MySQL database

## Structure
- frontend: HTML/CSS/JS pages (Auth, Dashboard, Skills, Mentorship, Analytics)
- backend: Flask app, models, routes, config, requirements
- database: MySQL schema with proper foreign keys
- ml: Matching logic and training script

## Setup
1. Create `.env` in project root:
   - MYSQL_HOST=localhost
   - MYSQL_DB=skillswap
   - MYSQL_USER=root
   - MYSQL_PASSWORD=yourpassword
   - JWT_SECRET_KEY=replace-this
   - SECRET_KEY=replace-this
   - CORS_ORIGINS=http://localhost:5000,http://localhost:5173
   - ADMIN_EMAIL=admin@example.com
2. Create database:
   - Import [schema.sql](file:///d:/alumini/SkillSwap/database/schema.sql)
3. Install backend deps:
   - `python -m venv .venv && .venv\\Scripts\\activate`
   - `pip install -r [requirements.txt](file:///d:/alumini/SkillSwap/backend/requirements.txt)`
4. Run backend:
   - From project root: `python -m backend.app`
5. Open frontend:
   - Serve files with any static server or open [index.html](file:///d:/alumini/SkillSwap/frontend/index.html)

## APIs
- POST /register
- POST /login
- POST /add-skill
- GET /users
- POST /skillswap/request
- GET /skillswap/requests
- POST /request-mentorship
- POST /mentorship/update
- GET /mentorship/sessions
- GET /get-matches
- GET /analytics
- Admin:
  - POST /admin/verify-alumni
  - POST /admin/remove-skill
  - GET /admin/reports

## Notes
- Use role-based access via JWT; admin validated via ADMIN_EMAIL
- Chart.js used for analytics visualizations
