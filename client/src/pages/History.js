import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import HistoryList from '../components/HistoryList';
import Loader from '../components/Loader';
import axios from '../utils/axios';

/**
 * History Page Component
 * Displays user's prediction history
 */
const History = () => {
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    try {
      setLoading(true);
      const response = await axios.get('/predictions');
      setHistory(response.data);
    } catch (err) {
      setError(err.response?.data?.message || 'Failed to load history');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm('Are you sure you want to delete this record?')) {
      return;
    }

    try {
      await axios.delete(`/predictions/${id}`);
      // Remove deleted item from state
      setHistory(history.filter((item) => item._id !== id));
    } catch (err) {
      alert(err.response?.data?.message || 'Failed to delete record');
    }
  };

  return (
    <div className="bg-gray-50">
      <Navbar />

      <div className="container mx-auto px-4 py-8 flex items-center" style={{ minHeight: 'calc(100vh - 64px)' }}>
        <div className="max-w-4xl mx-auto w-full">
          {/* Header */}
          <div className="bg-white rounded-lg shadow-md p-6 mb-6">
            <h1 className="text-3xl font-bold text-gray-800 mb-2">
              Prediction History
            </h1>
            <p className="text-gray-600">
              View all your past skin disease predictions
            </p>
          </div>

          {/* Stats Card */}
          <div className="bg-gradient-to-r from-primary-500 to-primary-600 text-white rounded-lg shadow-lg p-6 mb-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-primary-100 mb-1">Total Predictions</p>
                <p className="text-4xl font-bold">{history.length}</p>
              </div>
              <svg
                className="w-16 h-16 opacity-50"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth="2"
                  d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                />
              </svg>
            </div>
          </div>

          {/* Error Message */}
          {error && (
            <div className="bg-red-50 border border-red-400 text-red-700 px-4 py-3 rounded mb-6">
              {error}
            </div>
          )}

          {/* History List */}
          <div className="bg-white rounded-lg shadow-md p-6">
            {loading ? (
              <Loader message="Loading history..." />
            ) : (
              <HistoryList history={history} onDelete={handleDelete} />
            )}
          </div>
        </div>
      </div>
      <Footer />
    </div>
  );
};

export default History;
