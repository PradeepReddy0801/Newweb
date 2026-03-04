import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { saveUser } from '../utils/auth';

function LoginPage() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const navigate = useNavigate();

  const handleLogin = (e) => {
    e.preventDefault();
    if (!username) return alert('Provide username');
    // For now, simple client-side login (no backend auth).
    const user = { username };
    saveUser(user);
    alert('Logged in as ' + username + ' (demo)');
    navigate('/orders');
  }

  return (
    <div className="container py-5">
      <h1>Login</h1>
      <form onSubmit={handleLogin} className="w-50">
        <div className="mb-3">
          <label className="form-label">Username</label>
          <input className="form-control" value={username} onChange={e => setUsername(e.target.value)} />
        </div>
        <div className="mb-3">
          <label className="form-label">Password</label>
          <input type="password" className="form-control" value={password} onChange={e => setPassword(e.target.value)} />
        </div>
        <button className="btn btn-primary">Login</button>
      </form>
    </div>
  )
}

export default LoginPage;
