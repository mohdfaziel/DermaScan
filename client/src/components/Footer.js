import React from 'react';
import { Link } from 'react-router-dom';

/**
 * Footer Component
 * Displays footer navigation and information
 */
const Footer = () => {
  return (
    <footer className="bg-gray-800 text-white mt-auto">
      <div className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {/* About */}
          <div>
            <h3 className="text-lg font-semibold mb-4">About DermaScan</h3>
            <p className="text-gray-300 text-sm">
              AI-powered skin disease detection platform helping users identify 
              potential skin conditions quickly and accurately.
            </p>
          </div>

          {/* Quick Links */}
          <div>
            <h3 className="text-lg font-semibold mb-4">Quick Links</h3>
            <ul className="space-y-2 text-sm">
              <li>
                <Link to="/how-it-works" className="text-gray-300 hover:text-white transition">
                  How It Works & Guidelines
                </Link>
              </li>
              <li>
                <Link to="/dashboard" className="text-gray-300 hover:text-white transition">
                  Dashboard
                </Link>
              </li>
              <li>
                <Link to="/upload" className="text-gray-300 hover:text-white transition">
                  Upload Image
                </Link>
              </li>
              <li>
                <Link to="/history" className="text-gray-300 hover:text-white transition">
                  History
                </Link>
              </li>
            </ul>
          </div>

          {/* Disclaimer */}
          <div>
            <h3 className="text-lg font-semibold mb-4">Important Notice</h3>
            <p className="text-gray-300 text-sm">
              This tool is for educational purposes only. Always consult a 
              qualified healthcare professional for proper diagnosis and treatment.
            </p>
          </div>
        </div>

        <div className="border-t border-gray-700 mt-8 pt-6 text-center text-sm text-gray-400">
          <p>&copy; {new Date().getFullYear()} DermaScan. All rights reserved.</p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
