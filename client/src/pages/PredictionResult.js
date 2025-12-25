import React from 'react';
import { useLocation, useNavigate, Link } from 'react-router-dom';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import PredictionCard from '../components/PredictionCard';

/**
 * PredictionResult Page Component
 * Displays prediction results from ML model
 */
const PredictionResult = () => {
  const location = useLocation();
  const navigate = useNavigate();
  
  // Get prediction data from navigation state
  const { prediction, confidence, imageUrl } = location.state || {};

  // Redirect to upload page if no prediction data
  if (!prediction) {
    navigate('/upload');
    return null;
  }

  return (
    <div className="bg-gray-50">
      <Navbar />

      <div className="container mx-auto px-4 py-8 max-w-3xl flex items-center" style={{ minHeight: 'calc(100vh - 64px)' }}>
        <div className="w-full">
        <div className="max-w-3xl mx-auto">
          {/* Success Message */}
          <div className="bg-green-50 border border-green-400 text-green-700 px-6 py-4 rounded-lg mb-6 flex items-center">
            <svg
              className="w-6 h-6 mr-3"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth="2"
                d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
              />
            </svg>
            <span className="font-semibold">
              Analysis Complete! Your results are ready.
            </span>
          </div>

          {/* Prediction Card */}
          <PredictionCard
            prediction={prediction}
            confidence={confidence}
            imageUrl={imageUrl}
          />

          {/* Action Buttons */}
          <div className="flex flex-col sm:flex-row gap-4 mt-8">
            <Link
              to="/upload"
              className="flex-1 bg-primary-600 text-white py-3 px-6 rounded-lg font-semibold text-center hover:bg-primary-700 transition"
            >
              Analyze Another Image
            </Link>
            <Link
              to="/history"
              className="flex-1 bg-gray-600 text-white py-3 px-6 rounded-lg font-semibold text-center hover:bg-gray-700 transition"
            >
              View History
            </Link>
            <Link
              to="/dashboard"
              className="flex-1 bg-green-600 text-white py-3 px-6 rounded-lg font-semibold text-center hover:bg-green-700 transition"
            >
              Back to Dashboard
            </Link>
          </div>

          {/* Additional Information */}
          <div className="mt-8 bg-white rounded-lg shadow-md p-6">
            <h3 className="text-xl font-semibold text-gray-800 mb-4">
              What to do next?
            </h3>
            <div className="space-y-3 text-gray-700">
              <div className="flex items-start">
                <span className="text-primary-600 mr-3 text-xl">1.</span>
                <p>
                  <strong>Consult a Dermatologist:</strong> Schedule an appointment 
                  with a qualified dermatologist for professional diagnosis and treatment plan.
                </p>
              </div>
              <div className="flex items-start">
                <span className="text-primary-600 mr-3 text-xl">2.</span>
                <p>
                  <strong>Document Your Symptoms:</strong> Keep track of when symptoms 
                  appeared, any changes, and factors that make it better or worse.
                </p>
              </div>
              <div className="flex items-start">
                <span className="text-primary-600 mr-3 text-xl">3.</span>
                <p>
                  <strong>Avoid Self-Medication:</strong> Do not start any treatment 
                  without professional medical advice.
                </p>
              </div>
              <div className="flex items-start">
                <span className="text-primary-600 mr-3 text-xl">4.</span>
                <p>
                  <strong>Monitor Changes:</strong> Take photos regularly to track 
                  any progression or changes in the condition.
                </p>
              </div>
            </div>
          </div>
        </div>
        </div>
      </div>
      <Footer />
    </div>
  );
};

export default PredictionResult;
