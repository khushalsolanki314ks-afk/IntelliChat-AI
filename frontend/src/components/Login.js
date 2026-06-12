import React, { useState } from 'react';
import './Login.css';

const Login = ({ onLoginSuccess, onSwitchToOTP }) => {
  const [phone, setPhone] = useState('+911234567890'); // Demo phone
  const [password, setPassword] = useState('raj123'); // Demo password
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [showPassword, setShowPassword] = useState(false);

  const handleLogin = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      if (!phone.trim() || !password.trim()) {
        setError('Please enter both phone number and password');
        setLoading(false);
        return;
      }

      const response = await fetch('http://localhost:8000/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          phone: phone.trim(),
          password: password.trim(),
        }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        setError(errorData.detail || 'Login failed. Please check your credentials.');
        setLoading(false);
        return;
      }

      const data = await response.json();
      
      // Store token and user info in localStorage
      localStorage.setItem('auth_token', data.access_token);
      localStorage.setItem('user_info', JSON.stringify(data.user));
      localStorage.setItem('token_type', data.token_type);

      // Call success callback
      if (onLoginSuccess) {
        onLoginSuccess(data.user, data.access_token);
      }
    } catch (err) {
      setError('Connection error. Please try again.');
      console.error('Login error:', err);
    }

    setLoading(false);
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <div className="login-header">
          <h1>💬 BillMart Login</h1>
          <p>Access your account and get personalized financial assistance</p>
        </div>

        <form onSubmit={handleLogin}>
          <div className="form-group">
            <label htmlFor="phone">Phone Number:</label>
            <input
              type="tel"
              id="phone"
              value={phone}
              onChange={(e) => setPhone(e.target.value)}
              placeholder="+91 12345 67890"
              disabled={loading}
              className="form-input"
            />
            <small>Demo: +911234567890 or +919876543210</small>
          </div>

          <div className="form-group">
            <label htmlFor="password">Password:</label>
            <div className="password-input-group">
              <input
                type={showPassword ? 'text' : 'password'}
                id="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Enter your password"
                disabled={loading}
                className="form-input"
              />
              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                className="show-password-btn"
              >
                {showPassword ? '👁️' : '👁️‍🗨️'}
              </button>
            </div>
            <small>Demo: raj123 (for +911234567890) or priya123 (for +919876543210)</small>
          </div>

          {error && (
            <div className="error-message">
              ⚠️ {error}
            </div>
          )}

          <button
            type="submit"
            disabled={loading}
            className="login-btn"
          >
            {loading ? 'Logging in...' : 'Login with Password'}
          </button>
        </form>

        <div className="divider">
          <span>OR</span>
        </div>

        <button
          onClick={onSwitchToOTP}
          className="otp-btn"
          disabled={loading}
        >
          Login with OTP
        </button>

        <div className="login-info">
          <p>ℹ️ <strong>Demo Account 1:</strong></p>
          <ul>
            <li>Phone: +911234567890</li>
            <li>Password: raj123</li>
          </ul>
          <p style={{ marginTop: '10px' }}><strong>Demo Account 2:</strong></p>
          <ul>
            <li>Phone: +919876543210</li>
            <li>Password: priya123</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default Login;
