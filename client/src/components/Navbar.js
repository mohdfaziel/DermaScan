import React from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';

/**
 * Navbar Component
 * Navigation bar with authentication-aware menu
 */
const Navbar = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const user = JSON.parse(localStorage.getItem('user') || '{}');

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    navigate('/login');
  };

  const isActive = (path) => {
    return location.pathname === path ? 'bg-primary-700' : '';
  };

  return (
    <nav className="bg-primary-600 text-white shadow-lg">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center py-4">
          {/* Logo */}
          <Link to="/dashboard" className="text-2xl font-bold flex items-center">
            <span className="mr-2">🔬</span>
            DermaScan
          </Link>

          {/* Navigation Links */}
          <div className="flex items-center space-x-4">
            <Link 
              to="/dashboard" 
              className={`px-4 py-2 rounded hover:bg-primary-700 transition ${isActive('/dashboard')}`}
            >
              Dashboard
            </Link>
            <Link 
              to="/upload" 
              className={`px-4 py-2 rounded hover:bg-primary-700 transition ${isActive('/upload')}`}
            >
              Upload Image
            </Link>
            <Link 
              to="/history" 
              className={`px-4 py-2 rounded hover:bg-primary-700 transition ${isActive('/history')}`}
            >
              History
            </Link>
            <Link 
              to="/how-it-works" 
              className={`px-4 py-2 rounded hover:bg-primary-700 transition ${isActive('/how-it-works')}`}
            >
              How It Works
            </Link>
            
            {/* User Info */}
            <div className="flex items-center space-x-2 ml-4 border-l border-primary-500 pl-4">
              <span className="text-sm">👤 {user.name || 'User'}</span>
              <button
                onClick={handleLogout}
                className="px-4 py-2 bg-red-500 rounded hover:bg-red-600 transition"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
