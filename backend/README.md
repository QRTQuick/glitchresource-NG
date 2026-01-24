# GlitchResource-NG Backend

FastAPI backend for the Nigerian tech student resource platform.

## Features

- **Authentication**: JWT-based auth with Google OAuth support
- **Payments**: Paystack integration for ₦1,500/year subscriptions
- **Resources**: CRUD operations for UI templates, backend boilerplates, and mobile resources
- **Admin Panel**: User management and resource administration
- **Database**: PostgreSQL with SQLAlchemy ORM

## Quick Start

1. **Install Dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Set Environment Variables**
   Update your `.env.local` file with actual values:
   - `DATABASE_URL`: Your Neon PostgreSQL connection string
   - `GOOGLE_CLIENT_ID` & `GOOGLE_CLIENT_SECRET`: From Google Cloud Console
   - `PAYSTACK_SECRET_KEY`: From Paystack Dashboard
   - `SECRET_KEY`: Generate a secure random string

3. **Create Sample Data**
   ```bash
   python seed_data.py
   ```

4. **Run Development Server**
   ```bash
   python run.py
   ```

The API will be available at `http://localhost:8000`

## API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Default Accounts

After running `seed_data.py`:

- **Admin**: admin@glitchresource.ng / admin123
- **Student**: student@example.com / student123

## API Endpoints

### Authentication
- `POST /api/auth/signup` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/google` - Google OAuth login

### Users
- `GET /api/users/me` - Get current user info
- `GET /api/users/subscription-status` - Check subscription status

### Resources
- `GET /api/resources/` - List all resources (with filters)
- `GET /api/resources/{id}` - Get specific resource
- `GET /api/resources/{id}/content` - Get resource content (requires subscription)

### Payments
- `POST /api/payments/initialize` - Initialize Paystack payment
- `POST /api/payments/verify` - Verify payment and activate subscription
- `POST /api/payments/webhook` - Paystack webhook handler

### Admin
- `GET /api/admin/stats` - Platform statistics
- `GET /api/admin/users` - List all users
- `POST /api/admin/resources` - Create new resource
- `PUT /api/admin/resources/{id}` - Update resource
- `DELETE /api/admin/resources/{id}` - Delete resource

## Database Schema

- **users**: User accounts and profiles
- **subscriptions**: User subscription status
- **resources**: UI templates, backend boilerplates, mobile resources
- **payments**: Payment transactions and history

## Deployment

The backend is configured for deployment on Railway, Render, or similar platforms. Make sure to:

1. Set all environment variables in your hosting platform
2. Use the production database URL
3. Set `FASTAPI_ENV=production`
4. Configure proper CORS origins