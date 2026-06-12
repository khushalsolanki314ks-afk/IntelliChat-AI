# BillMart Chatbot - Authentication & User-Specific Data Implementation

## Overview

This implementation adds complete user authentication with JWT tokens, OTP verification, and user-specific data retrieval to the BillMart Chatbot system.

### Key Features Implemented

✅ **Authentication System**
- Phone number + Password login
- OTP-based login with 5-minute expiration
- JWT token generation and validation
- Password hashing with bcrypt
- Session persistence using localStorage

✅ **User-Specific Data**
- Authenticated access to personalized borrower information
- Outstanding amounts, invoice details, credit scores
- User profile endpoint with full borrower data
- Role-based access control (borrower vs internal users)

✅ **Security**
- Backend routes require valid JWT tokens
- Users can only access their own data (unless internal role)
- Token expiration handling on frontend
- Automatic logout on expired/invalid tokens

✅ **Frontend Integration**
- Beautiful login UI with password and OTP options
- Session persistence across page refreshes
- Logout functionality
- User welcome greeting with personalized data
- Demo credentials for testing

---

## Demo Accounts

### Account 1 - Raj Kumar
- **Phone:** +911234567890
- **Password:** raj123
- **OTP:** (sent via API - shown in console for demo)
- **Borrower ID:** BRW001
- **Outstanding Amount:** ₹50,000

### Account 2 - Priya Singh
- **Phone:** +919876543210
- **Password:** priya123
- **OTP:** (sent via API - shown in console for demo)
- **Borrower ID:** BRW002
- **Outstanding Amount:** ₹1,25,000

---

## Setup Instructions

### Backend Setup

1. **Install dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   - The `.env` file already contains the Gemini API key
   - For production, update the JWT secret key in `api_server/auth.py`

3. **Start the backend server:**
   ```bash
   python -m uvicorn api_server.main:app --reload --host 0.0.0.0 --port 8000
   ```
   
   Or use the provided batch file:
   ```bash
   run_backend.bat
   ```

### Frontend Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Start the frontend development server:**
   ```bash
   npm start
   ```
   
   Or use the provided batch file:
   ```bash
   run_frontend.bat
   ```

3. **Access the application:**
   - Open http://localhost:3000 in your browser
   - You will be greeted with the login screen

---

## API Endpoints

### Authentication Endpoints

#### 1. Send OTP
```
POST /auth/send-otp
Content-Type: application/json

{
  "phone": "+911234567890"
}

Response:
{
  "message": "OTP sent successfully",
  "otp": "123456",          # Demo only - remove in production
  "expires_in": "5 minutes"
}
```

#### 2. Verify OTP
```
POST /auth/verify-otp
Content-Type: application/json

{
  "phone": "+911234567890",
  "otp": "123456"
}

Response:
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

#### 3. Password Login
```
POST /auth/login
Content-Type: application/json

{
  "phone": "+911234567890",
  "password": "raj123"
}

Response: (same as /auth/verify-otp)
```

#### 4. Get User Profile
```
GET /auth/profile
Authorization: Bearer <access_token>

Response:
{
  "phone": "+911234567890",
  "name": "Raj Kumar",
  "borrower_id": "BRW001",
  "role": "borrower",
  "company_name": "Raj Traders",
  "outstanding_amount": "₹50,000",
  "active_invoices": 3,
  "credit_score": 720
}
```

### Protected Chat Endpoint

#### Chat (Requires Authentication)
```
POST /chat
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "message": "What is my outstanding amount?",
  "conversation_history": [],
  "user_role": "borrower",
  "borrower_id": "BRW001",
  "language": "hi"
}

Response:
{
  "status": "success",
  "response": "For Raj Kumar, your current outstanding amount is ₹50,000...",
  "borrower_id": "BRW001",
  "user_name": "Raj Kumar",
  "role": "borrower",
  "timestamp": "2024-04-21T10:30:45.123456"
}
```

### Other Endpoints

- `GET /` - Health check
- `GET /products` - Get available products (public)
- `GET /faq` - Get FAQ (public)
- `GET /analytics` - Get analytics (public)
- `POST /query` - Query borrower data (requires auth)
- `POST /search-kb` - Search knowledge base (public)

---

## Frontend Components

### Login.js
- Phone number and password input
- "Show/Hide" password toggle
- Error messaging
- Demo credentials display
- Switch to OTP option

### OTPLogin.js
- Phone number input
- OTP verification with 5-minute countdown
- Auto-clear expired OTP
- Back to password login option

### Chatbot.js (Updated)
- Accepts `authToken` prop
- Includes `Authorization` header in requests
- Handles 401 errors gracefully
- Displays user name and borrower ID

### App.js (Updated)
- Session persistence on mount
- Login/logout state management
- Protected route (shows login if not authenticated)
- User welcome greeting with personalized data
- Logout button

---

## File Structure

```
billmart-chatbot/
├── backend/
│   ├── api_server/
│   │   ├── auth.py                 # NEW - Authentication module
│   │   ├── main.py                 # Updated - Added auth endpoints
│   │   └── __init__.py
│   ├── requirements.txt             # Updated - Added JWT/password libs
│   └── ...other files...
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Login.js            # NEW - Login component
│   │   │   ├── Login.css           # NEW - Login styles
│   │   │   ├── OTPLogin.js         # NEW - OTP component
│   │   │   ├── OTPLogin.css        # NEW - OTP styles
│   │   │   ├── Chatbot.js          # Updated - Auth token support
│   │   │   └── ...other components...
│   │   ├── App.js                  # Updated - Auth management
│   │   └── ...other files...
│   └── ...other files...
└── ...other files...
```

---

## Testing Flow

### 1. Password Login Flow
1. Open http://localhost:3000
2. Enter phone: `+911234567890`
3. Enter password: `raj123`
4. Click "Login with Password"
5. ✓ Redirected to chatbot with user profile

### 2. OTP Login Flow
1. Open http://localhost:3000
2. Click "Login with OTP"
3. Enter phone: `+911234567890`
4. Click "Send OTP"
5. See demo OTP in console/browser
6. Enter the 6-digit OTP
7. Click "Verify OTP"
8. ✓ Redirected to chatbot with user profile

### 3. Authenticated Chat
1. After login, ask a question like:
   - "What is my outstanding amount?"
   - "बकाया राशि कितनी है?" (Hindi)
   - "Show my invoice details"
2. ✓ Chatbot returns user-specific information

### 4. Session Persistence
1. After login, refresh the page
2. ✓ Still logged in (token persisted in localStorage)
3. Close and reopen browser
4. ✓ Still logged in (session restored)

### 5. Logout
1. Click "Logout" button
2. ✓ Redirected to login screen
3. Session cleared from localStorage

---

## Production Deployment Checklist

- [ ] Change JWT secret key in `backend/api_server/auth.py` (line 14)
- [ ] Remove OTP from response body (only send via SMS)
- [ ] Implement real SMS provider (Twilio, AWS SNS, etc.)
- [ ] Enable HTTPS/SSL
- [ ] Use environment variables for sensitive config
- [ ] Implement rate limiting on auth endpoints
- [ ] Add CAPTCHA to prevent brute force
- [ ] Use secure session storage (httpOnly cookies)
- [ ] Add logging and monitoring
- [ ] Implement refresh token mechanism
- [ ] Add 2FA/MFA support
- [ ] Test security with penetration testing

---

## Troubleshooting

### Backend Issues

1. **Module not found: auth**
   - Ensure `api_server/auth.py` exists in the correct location
   - Check Python path is correct

2. **JWT import errors**
   - Run: `pip install python-jose PyJWT passlib --upgrade`

3. **CORS errors**
   - Verify frontend is running on port 3000
   - Check CORS configuration in `main.py`

### Frontend Issues

1. **Login page doesn't appear**
   - Check browser console for errors
   - Verify `Login.js` and `OTPLogin.js` exist in components folder

2. **Auth token not persisting**
   - Check localStorage in browser DevTools
   - Verify `localStorage.setItem` is working

3. **401 Unauthorized errors**
   - Ensure token is valid and not expired
   - Check `Authorization` header format: `Bearer <token>`
   - Verify backend is validating tokens correctly

### API Issues

1. **OTP expires too quickly**
   - Change `OTP_EXPIRE_MINUTES` in `auth.py` (line 13)

2. **Token expires too quickly**
   - Change `ACCESS_TOKEN_EXPIRE_MINUTES` in `auth.py` (line 11)

3. **Wrong user data displayed**
   - Verify `borrower_id` is correctly extracted from token
   - Check mock database has correct borrower data

---

## Next Steps / Future Enhancements

1. **Database Integration**
   - Replace mock database with real database (PostgreSQL, MongoDB)
   - Implement user registration endpoint

2. **Advanced Features**
   - Multi-factor authentication (MFA)
   - Refresh token rotation
   - Account recovery/password reset
   - User activity logging

3. **Performance**
   - Implement caching for user data
   - Add rate limiting
   - Optimize token validation

4. **Frontend**
   - Add forgot password flow
   - Implement user profile/settings page
   - Add transaction history view
   - Create invoice details view

5. **Mobile**
   - React Native app with same auth
   - Push notification support
   - Offline mode

---

## Support & Questions

For issues or questions, check:
1. Browser console for JavaScript errors
2. Backend terminal for server errors
3. Network tab in DevTools for API responses
4. This README's Troubleshooting section

---

## Security Notes

- Never commit API keys or secrets to version control
- Always use HTTPS in production
- Implement rate limiting to prevent brute force attacks
- Regularly rotate JWT secret keys
- Use strong, unique passwords
- Implement CSRF protection
- Keep dependencies updated
- Use Content Security Policy (CSP) headers
- Implement proper error handling (don't expose sensitive info)

---

## License

This project is part of BillMart Fintech Private Limited.

---

**Last Updated:** April 21, 2026
**Version:** 2.1.0 (With Authentication & User-Specific Data)
