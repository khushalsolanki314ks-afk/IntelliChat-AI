import React, { useState } from 'react';
import './OTPLogin.css';

const OTPLogin = ({ onLoginSuccess, onSwitchToPassword }) => {
  const [phone, setPhone] = useState('+911234567890');
  const [otp, setOTP] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [otpSent, setOTPSent] = useState(false);
  const [generatedOTP, setGeneratedOTP] = useState(''); // For demo only
  const [countdown, setCountdown] = useState(0);

  const handleSendOTP = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      if (!phone.trim()) {
        setError('Please enter your phone number');
        setLoading(false);
        return;
      }

      const response = await fetch('http://localhost:8000/auth/send-otp', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ phone: phone.trim() }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        setError(errorData.detail || 'Failed to send OTP');
        setLoading(false);
        return;
      }

      const data = await response.json();
      setGeneratedOTP(data.otp); // For demo, show the OTP
      setOTPSent(true);
      setCountdown(300); // 5 minutes countdown

      // Start countdown timer
      const timer = setInterval(() => {
        setCountdown((prev) => {
          if (prev <= 1) {
            clearInterval(timer);
            setOTPSent(false);
            setOTP('');
            return 0;
          }
          return prev - 1;
        });
      }, 1000);
    } catch (err) {
      setError('Connection error. Please try again.');
      console.error('Send OTP error:', err);
    }

    setLoading(false);
  };

  const handleVerifyOTP = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      if (!otp.trim()) {
        setError('Please enter the OTP');
        setLoading(false);
        return;
      }

      const response = await fetch('http://localhost:8000/auth/verify-otp', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          phone: phone.trim(),
          otp: otp.trim(),
        }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        setError(errorData.detail || 'Invalid OTP. Please try again.');
        setLoading(false);
        return;
      }

      const data = await response.json();

      // Store token and user info
      localStorage.setItem('auth_token', data.access_token);
      localStorage.setItem('user_info', JSON.stringify(data.user));
      localStorage.setItem('token_type', data.token_type);

      if (onLoginSuccess) {
        onLoginSuccess(data.user, data.access_token);
      }
    } catch (err) {
      setError('Connection error. Please try again.');
      console.error('Verify OTP error:', err);
    }

    setLoading(false);
  };

  const formatCountdown = () => {
    const minutes = Math.floor(countdown / 60);
    const seconds = countdown % 60;
    return `${minutes}:${seconds.toString().padStart(2, '0')}`;
  };

  if (otpSent) {
    return (
      <div className="otp-container">
        <div className="otp-card">
          <div className="otp-header">
            <h1>📱 Verify OTP</h1>
            <p>Enter the 6-digit OTP sent to {phone}</p>
          </div>

          <form onSubmit={handleVerifyOTP}>
            <div className="form-group">
              <label htmlFor="otp">Enter OTP:</label>
              <input
                type="text"
                id="otp"
                value={otp}
                onChange={(e) => setOTP(e.target.value.replace(/[^0-9]/g, '').slice(0, 6))}
                placeholder="000000"
                disabled={loading}
                maxLength="6"
                className="otp-input"
              />
              <small>Demo OTP: {generatedOTP}</small>
            </div>

            <div className="countdown">
              ⏱️ OTP expires in: <strong>{formatCountdown()}</strong>
            </div>

            {error && (
              <div className="error-message">
                ⚠️ {error}
              </div>
            )}

            <button
              type="submit"
              disabled={loading || otp.length < 6}
              className="verify-btn"
            >
              {loading ? 'Verifying...' : 'Verify OTP'}
            </button>
          </form>

          <button
            onClick={() => {
              setOTPSent(false);
              setOTP('');
              setError('');
            }}
            className="back-btn"
            disabled={loading}
          >
            ← Go Back
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="otp-login-container">
      <div className="otp-login-card">
        <div className="otp-login-header">
          <h1>🔐 Login with OTP</h1>
          <p>Enter your phone number to receive an OTP</p>
        </div>

        <form onSubmit={handleSendOTP}>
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

          {error && (
            <div className="error-message">
              ⚠️ {error}
            </div>
          )}

          <button
            type="submit"
            disabled={loading}
            className="send-otp-btn"
          >
            {loading ? 'Sending...' : 'Send OTP'}
          </button>
        </form>

        <button
          onClick={onSwitchToPassword}
          className="password-link-btn"
          disabled={loading}
        >
          ← Back to Password Login
        </button>
      </div>
    </div>
  );
};

export default OTPLogin;
