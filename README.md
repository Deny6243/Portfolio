# Said's Python Portfolio Backend (FastAPI)

This is a production-ready Web API built with **FastAPI** to accompany your elite developer portfolio. It includes schema-validated endpoints for retrieving project listings and handling client contact form submissions.

## Setup Instructions

### 1. Local Development
Make sure you have Python 3.10+ installed.

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual env (Mac/Linux)
source venv/bin/activate
# Or on Windows
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server locally
uvicorn main:app --reload --port 8000
```
Your server will run at `http://127.0.0.1:8000`. You can explore the interactive documentation Swagger UI at `http://127.0.0.1:8000/docs`.

---

## 2. Deploying to Render (Free Web Service)

This backend is designed with auto-detecting environment ports and CORS middleware configuration, making it perfectly ready for **Render**.

1. **Commit to GitHub**: Upload this `/backend` directory (or entire repository) to your GitHub account.
2. **Create Render Service**:
   - Go to [render.com](https://render.com/) and register.
   - Click **New +** and select **Web Service**.
   - Connect your GitHub repository.
3. **Configure Service Details**:
   - **Name**: `said-python-portfolio-api`
   - **Environment**: `Python`
   - **Root Directory**: `backend` (if you kept it in a subfolder, otherwise leave blank if folder is root)
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. **Deploy**: Click **Deploy Web Service** button. Render will build the image and serve your API over secure HTTPS!
