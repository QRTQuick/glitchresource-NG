# 🚀 GlitchResource-NG Replit Deployment Guide

## Quick Setup for Replit

### 1. **Import to Replit**
1. Go to [Replit](https://replit.com)
2. Click "Create Repl"
3. Choose "Import from GitHub"
4. Paste your repo URL: `https://github.com/QRTQuick/glitchresource-NG.git`

### 2. **Environment Variables Setup**
In Replit, go to "Secrets" tab and add these environment variables:

#### **Required for Basic Functionality:**
```
DATABASE_URL=sqlite:///./glitchresource.db
SECRET_KEY=your_super_secret_jwt_key_here_change_in_production
JWT_SECRET=your_super_secret_jwt_key_here_change_in_production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080
ALLOWED_ORIGINS=https://your-replit-url.replit.app,http://localhost:3000
FRONTEND_URL=https://your-replit-url.replit.app
BACKEND_URL=https://your-replit-url.replit.app
```

#### **For Flutterwave Integration (Student-friendly, no age restrictions):**
```
FLUTTERWAVE_PUBLIC_KEY=FLWPUBK_TEST-your_flutterwave_public_key
FLUTTERWAVE_SECRET_KEY=FLWSECK_TEST-your_flutterwave_secret_key
FLUTTERWAVE_WEBHOOK_SECRET=your_flutterwave_webhook_secret
```

#### **For Google OAuth (Get from Google Cloud Console):**
```
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret
GOOGLE_REDIRECT_URI=https://your-replit-url.replit.app/auth/google/callback
```

### 3. **Get Flutterwave API Keys (Student-Friendly)**

**Why Flutterwave?** ✅ No age restrictions, supports Nigerian students, easy verification

1. **Sign up at [Flutterwave](https://flutterwave.com)**
   - Create account with your email
   - No strict age verification required
   - Student-friendly platform

2. **Get Test Keys:**
   - Go to Settings → API Keys
   - Copy your **Test Public Key** (starts with `FLWPUBK_TEST-`)
   - Copy your **Test Secret Key** (starts with `FLWSECK_TEST-`)

3. **Set up Webhook:**
   - In Flutterwave Dashboard → Settings → Webhooks
   - Add webhook URL: `https://your-replit-url.replit.app/api/flutterwave/webhook`
   - Copy the webhook secret

#### **Alternative Student-Friendly Payment Platforms:**
- **Korapay** - [korapay.com](https://korapay.com) (Very student-friendly)
- **Monnify** - [monnify.com](https://monnify.com) (Bank transfer focused)
- **Squadco** - [squadco.com](https://squadco.com) (Youth-friendly)

### 4. **Free Subdomain Options**

You don't need to buy a domain! Use these free options:

#### **Replit Subdomain (Recommended):**
- **Your URL:** `https://your-app-name.replit.app`
- **Automatic HTTPS**
- **No setup required**

#### **Other Free Options:**
- **Netlify:** `your-app.netlify.app`
- **Vercel:** `your-app.vercel.app`
- **Railway:** `your-app.railway.app`

### 4. **Get Google OAuth Credentials**

1. **Go to [Google Cloud Console](https://console.cloud.google.com)**
2. **Create a new project** or select existing
3. **Enable Google+ API:**
   - Go to APIs & Services → Library
   - Search for "Google+ API" and enable it
4. **Create OAuth 2.0 credentials:**
   - Go to APIs & Services → Credentials
   - Click "Create Credentials" → OAuth 2.0 Client IDs
   - Application type: Web application
   - Authorized redirect URIs: `https://your-replit-url.replit.app/auth/google/callback`
   - Copy Client ID and Client Secret

### 5. **Run the Application**

In Replit terminal, run:

```bash
# Install Python dependencies
cd backend
pip install -r requirements.txt

# Initialize database with sample data
python create_db.py

# Start the backend server
python main.py
```

The app will be available at your Replit URL!

### 6. **Test Accounts**

After running `create_db.py`, you can test with:

- **Admin**: admin@glitchresource.ng / admin123
- **Student**: student@example.com / student123

### 7. **Frontend Development (Optional)**

If you want to run the React frontend separately:

```bash
# Install Node.js dependencies
npm install

# Start development server
npm run dev
```

## 🔧 **Troubleshooting**

### **Common Issues:**

1. **"Module not found" errors:**
   ```bash
   pip install -r backend/requirements.txt
   ```

2. **Database errors:**
   ```bash
   cd backend && python create_db.py
   ```

3. **CORS errors:**
   - Make sure `ALLOWED_ORIGINS` includes your Replit URL
   - Update `FRONTEND_URL` and `BACKEND_URL` in secrets

4. **Payment not working:**
   - Verify Flutterwave keys are correct
   - Check webhook URL is accessible
   - Ensure you're using test keys for development
   - Try alternative: Korapay or Monnify for students

### **Production Deployment:**

1. **Switch to Live Flutterwave Keys:**
   - Replace `FLWPUBK_TEST-` with `FLWPUBK-`
   - Replace `FLWSECK_TEST-` with `FLWSECK-`

2. **Update Environment:**
   ```
   NODE_ENV=production
   FASTAPI_ENV=production
   ```

3. **Use PostgreSQL for Production:**
   - Get a Neon database URL
   - Replace `DATABASE_URL` with your Neon connection string

## 🎯 **Features Ready:**

✅ **User Authentication** (Login/Signup)  
✅ **Resource Library** (5 sample resources)  
✅ **Admin Panel** (User management)  
✅ **Payment Integration** (Paystack ready)  
✅ **Database** (SQLite for development)  
✅ **API Documentation** (FastAPI auto-docs at `/docs`)  

## 🚀 **Next Steps:**

1. **Add more resources** via admin panel
2. **Customize branding** and colors
3. **Set up email notifications**
4. **Add analytics tracking**
5. **Launch marketing campaign** for Nigerian students!

Your GlitchResource-NG platform is ready to serve Nigerian tech students! 🇳🇬