import React, { useState, useEffect } from 'react';
import Chatbot from './components/Chatbot';
import Login from './components/Login';
import OTPLogin from './components/OTPLogin';

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [authToken, setAuthToken] = useState(null);
  const [userInfo, setUserInfo] = useState(null);
  const [userRole, setUserRole] = useState('borrower');
  const [language, setLanguage] = useState('hi');
  const [analytics, setAnalytics] = useState(null);
  const [showDashboard, setShowDashboard] = useState(false);
  const [loginMode, setLoginMode] = useState('password'); // 'password' or 'otp'

  // Check for existing session on component mount
  useEffect(() => {
    const savedToken = localStorage.getItem('auth_token');
    const savedUserInfo = localStorage.getItem('user_info');
    
    if (savedToken && savedUserInfo) {
      setAuthToken(savedToken);
      setUserInfo(JSON.parse(savedUserInfo));
      setIsAuthenticated(true);
      setUserRole(JSON.parse(savedUserInfo).role);
      fetchAnalytics(savedToken);
    }
  }, []);

  const fetchAnalytics = async (token = authToken) => {
    try {
      const response = await fetch('http://localhost:8000/analytics');
      if (response.ok) {
        const data = await response.json();
        setAnalytics(data);
      }
    } catch (error) {
      console.log('Analytics not available yet');
    }
  };

  const handleLoginSuccess = (user, token) => {
    setUserInfo(user);
    setAuthToken(token);
    setIsAuthenticated(true);
    setUserRole(user.role);
    fetchAnalytics(token);
  };

  const handleLogout = () => {
    localStorage.removeItem('auth_token');
    localStorage.removeItem('user_info');
    localStorage.removeItem('token_type');
    setIsAuthenticated(false);
    setAuthToken(null);
    setUserInfo(null);
    setLoginMode('password');
  };

  // Show login screen if not authenticated
  if (!isAuthenticated) {
    return (
      <>
        {loginMode === 'password' ? (
          <Login
            onLoginSuccess={handleLoginSuccess}
            onSwitchToOTP={() => setLoginMode('otp')}
          />
        ) : (
          <OTPLogin
            onLoginSuccess={handleLoginSuccess}
            onSwitchToPassword={() => setLoginMode('password')}
          />
        )}
      </>
    );
  }

  // Show main chatbot interface after login
  return (
    <div style={{ padding: '20px', backgroundColor: '#f5f5f5', minHeight: '100vh' }}>
      <div style={{ textAlign: 'center', marginBottom: '30px' }}>
        <h1 style={{ color: '#2c3e50', fontSize: '2.5em', margin: '10px 0' }}>💬 BillMart AI Assistant</h1>
        <p style={{ color: '#666', fontSize: '1.2em', margin: '5px 0' }}>Welcome, {userInfo?.name || 'User'}!</p>
        <p style={{ fontSize: '14px', color: '#888', margin: '5px 0' }}>Digital lending solutions for MSMEs across India</p>
        
        <div style={{ marginTop: '20px', display: 'flex', justifyContent: 'center', gap: '18px', flexWrap: 'wrap', alignItems: 'center' }}>
          <div>
            <label style={{ marginRight: '10px', fontWeight: 'bold' }}>Language:</label>
            <select value={language} onChange={(e) => setLanguage(e.target.value)} style={{ padding: '8px 12px', borderRadius: '5px', border: '2px solid #667eea', fontSize: '1em', cursor: 'pointer' }}>
              <option value="hi">हिंदी (Hindi)</option>
              <option value="en">English</option>
            </select>
          </div>
          
          <div>
            <label style={{ marginRight: '10px', fontWeight: 'bold' }}>📊 {userInfo?.borrower_id}</label>
          </div>
        </div>

        <div style={{ marginTop: '20px' }}>
          <button 
            onClick={() => setShowDashboard(!showDashboard)} 
            style={{ 
              padding: '10px 20px', 
              backgroundColor: '#667eea', 
              color: 'white', 
              border: 'none', 
              borderRadius: '5px', 
              cursor: 'pointer',
              fontSize: '1em',
              marginRight: '10px'
            }}
          >
            {showDashboard ? 'Hide Dashboard' : 'Show Dashboard'}
          </button>
          <button 
            onClick={() => fetchAnalytics()} 
            style={{ 
              padding: '10px 20px', 
              backgroundColor: '#28a745', 
              color: 'white', 
              border: 'none', 
              borderRadius: '5px', 
              cursor: 'pointer',
              fontSize: '1em',
              marginRight: '10px'
            }}
          >
            Refresh Analytics
          </button>
          <button 
            onClick={handleLogout} 
            style={{ 
              padding: '10px 20px', 
              backgroundColor: '#f44336', 
              color: 'white', 
              border: 'none', 
              borderRadius: '5px', 
              cursor: 'pointer',
              fontSize: '1em'
            }}
          >
            Logout
          </button>
        </div>
      </div>

      {showDashboard && analytics && (
        <div style={{ 
          maxWidth: '800px', 
          margin: '0 auto 30px auto', 
          backgroundColor: 'white', 
          padding: '20px', 
          borderRadius: '10px', 
          boxShadow: '0 2px 10px rgba(0,0,0,0.1)' 
        }}>
          <h2 style={{ color: '#2c3e50', textAlign: 'center', marginBottom: '20px' }}>Analytics Dashboard</h2>
          <div style={{ display: 'flex', justifyContent: 'space-around', flexWrap: 'wrap' }}>
            <div style={{ 
              backgroundColor: '#667eea', 
              color: 'white', 
              padding: '15px', 
              borderRadius: '8px', 
              textAlign: 'center',
              minWidth: '120px',
              margin: '10px'
            }}>
              <h3 style={{ margin: '0 0 5px 0', fontSize: '2em' }}>{analytics.total_queries}</h3>
              <p style={{ margin: '0', fontSize: '0.9em' }}>Total Queries</p>
            </div>
            <div style={{ 
              backgroundColor: '#28a745', 
              color: 'white', 
              padding: '15px', 
              borderRadius: '8px', 
              textAlign: 'center',
              minWidth: '120px',
              margin: '10px'
            }}>
              <h3 style={{ margin: '0 0 5px 0', fontSize: '2em' }}>{analytics.by_role?.borrower || 0}</h3>
              <p style={{ margin: '0', fontSize: '0.9em' }}>Borrower Queries</p>
            </div>
            <div style={{ 
              backgroundColor: '#ffc107', 
              color: 'black', 
              padding: '15px', 
              borderRadius: '8px', 
              textAlign: 'center',
              minWidth: '120px',
              margin: '10px'
            }}>
              <h3 style={{ margin: '0 0 5px 0', fontSize: '2em' }}>{analytics.by_role?.internal || 0}</h3>
              <p style={{ margin: '0', fontSize: '0.9em' }}>Internal Queries</p>
            </div>
          </div>
          {analytics.recent_queries && analytics.recent_queries.length > 0 && (
            <div style={{ marginTop: '20px' }}>
              <h3 style={{ color: '#2c3e50', marginBottom: '10px' }}>Recent Queries</h3>
              <div style={{ maxHeight: '150px', overflowY: 'auto', backgroundColor: '#f8f9fa', padding: '10px', borderRadius: '5px' }}>
                {analytics.recent_queries.slice(0, 5).map((query, index) => (
                  <div key={index} style={{ 
                    marginBottom: '8px', 
                    padding: '5px', 
                    backgroundColor: 'white', 
                    borderRadius: '3px',
                    fontSize: '0.9em'
                  }}>
                    <strong>{query.role}:</strong> {query.message.substring(0, 50)}{query.message.length > 50 ? '...' : ''}
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
      
      <div style={{ maxWidth: '600px', margin: '0 auto' }}>
        <Chatbot 
          userRole={userRole} 
          borrowerId={userInfo?.borrower_id} 
          language={language}
          authToken={authToken}
        />
      </div>
    </div>
  );
}


export default App;

