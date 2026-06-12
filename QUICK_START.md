# Quick Start Guide - BillMart Chatbot with Authentication

## One-Command Start (Windows)

### Terminal 1 - Backend
```bash
cd backend
uvicorn api_server.main:app --reload --host 0.0.0.0 --port 8000
```

### Terminal 2 - Frontend
```bash
cd frontend
npm start
```

Then open: **http://localhost:3000**

---

## Login Credentials (Demo)

### Option 1: Raj Kumar
- **Phone:** +911234567890
- **Password:** raj123

### Option 2: Priya Singh  
- **Phone:** +919876543210
- **Password:** priya123

### OTP Login
- Both accounts use same phone/password
- Click "Login with OTP" to test OTP flow
- OTP will be displayed in backend console (for demo)

---

## Testing Features

### 1. Ask About Your Data
After login, try these questions:
- "What is my outstanding amount?"
- "बकाया राशि बताइए" (Hindi)
- "Show my invoice details"
- "What is my credit score?"

### 2. Test Session Persistence
- Login successfully
- Refresh browser (F5)
- ✓ Still logged in

### 3. Test Logout
- Click "Logout" button
- ✓ Redirected to login

### 4. Test Language Switch
- Use language dropdown to switch between Hindi/English
- All chatbot responses update accordingly

---

## Architecture

```
User Login (Frontend)
    ↓
Phone + Password/OTP (Backend Validation)
    ↓
JWT Token Generated & Stored in localStorage
    ↓
Authenticated API Calls (Token in header)
    ↓
Backend Validates Token
    ↓
User-Specific Data Retrieved & Returned
    ↓
Frontend Displays Personalized Information
```

---

## Key Files Modified/Created

### Backend
- ✅ `backend/api_server/auth.py` - NEW authentication module
- ✅ `backend/api_server/main.py` - Updated with auth endpoints & JWT validation
- ✅ `backend/requirements.txt` - Added JWT/password libraries

### Frontend
- ✅ `frontend/src/components/Login.js` - NEW login component
- ✅ `frontend/src/components/Login.css` - NEW login styles
- ✅ `frontend/src/components/OTPLogin.js` - NEW OTP component
- ✅ `frontend/src/components/OTPLogin.css` - NEW OTP styles
- ✅ `frontend/src/App.js` - Updated with auth management
- ✅ `frontend/src/components/Chatbot.js` - Updated to include auth token

---

## API Endpoints Summary

### Public (No auth required)
- `GET /` - Health check
- `GET /products` - Product list
- `GET /faq` - FAQ
- `GET /analytics` - Analytics

### Authentication
- `POST /auth/send-otp` - Send OTP
- `POST /auth/verify-otp` - Verify OTP & get token
- `POST /auth/login` - Login with password

### Protected (Auth token required)
- `GET /auth/profile` - Get user profile
- `POST /chat` - Chat endpoint
- `POST /query` - Query borrower data

---

## Response Examples

### Login Success
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "phone": "+911234567890",
    "name": "Raj Kumar",
    "borrower_id": "BRW001",
    "role": "borrower"
  },
  "message": "Login successful"
}
```

### Chat Response
```json
{
  "status": "success",
  "response": "For Raj Kumar, your current outstanding amount is ₹50,000 and there are 3 active invoices.",
  "borrower_id": "BRW001",
  "user_name": "Raj Kumar",
  "role": "borrower"
}
```

---

## Troubleshooting

### 401 Unauthorized on Chat
- Token expired or invalid
- Check localStorage has valid token
- Login again

### "Backend is not running" Error
- Start backend on port 8000
- Check http://localhost:8000/ responds

### "Cannot find module" in Frontend
- Run `npm install` in frontend folder
- Delete `node_modules` and reinstall if issues persist

### Port already in use
- Backend: Change port 8000 to 8001 in command
- Frontend: Port 3000 usually auto-selects alternate

---

## Security Reminders

⚠️ **This is a DEMO setup**

For production:
- [ ] Don't display OTP in response
- [ ] Use real SMS provider (Twilio, AWS SNS)
- [ ] Change JWT secret from `auth.py`
- [ ] Use HTTPS/SSL
- [ ] Implement rate limiting
- [ ] Use environment variables for secrets
- [ ] Add input validation
- [ ] Implement CAPTCHA
- [ ] Use secure cookies (httpOnly, sameSite)

---

## Performance Tips

- Chatbot responses cached locally when possible
- Analytics refreshed on-demand
- Token stored in localStorage (no server session needed)
- JWT validation is stateless (no database lookups)

---

## Next Steps

1. ✅ User authentication working
2. ✅ User-specific data retrieval  
3. ⏭️ Add forgot password feature
4. ⏭️ Add user profile/settings page
5. ⏭️ Add transaction history
6. ⏭️ Mobile app (React Native)

---

## Need Help?

1. Check browser console for errors (F12)
2. Check backend terminal for server errors
3. Verify ports 3000 and 8000 are not in use
4. Check network tab for API responses
5. Review SETUP_AND_USAGE.md for detailed info

---

**Ready to test?**
```
Terminal 1: cd backend && uvicorn api_server.main:app --reload --host 0.0.0.0 --port 8000
Terminal 2: cd frontend && npm start
Browser: http://localhost:3000
```

Enjoy! 🚀
