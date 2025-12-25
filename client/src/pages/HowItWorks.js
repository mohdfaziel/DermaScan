import React from 'react';
import { Link } from 'react-router-dom';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';

/**
 * HowItWorks Page Component
 * Comprehensive guide on using DermaScan
 */
const HowItWorks = () => {
  return (
    <div className="bg-gray-50">
      <Navbar />

      <div className="container mx-auto px-4 py-8 max-w-4xl flex items-center" style={{ minHeight: 'calc(100vh - 64px)' }}>
        <div className="w-full">
        {/* Header */}
        <div className="bg-white rounded-lg shadow-md p-8 mb-8">
          <h1 className="text-4xl font-bold text-primary-600 mb-4">
            How It Works & Guidelines
          </h1>
          <p className="text-lg text-gray-700 leading-relaxed">
            Welcome to DermaScan! Our AI-powered platform helps you identify potential skin conditions 
            quickly and accurately. This guide will walk you through everything you need to know to 
            get the most out of our service.
          </p>
        </div>

        {/* How It Works Section */}
        <div className="bg-white rounded-lg shadow-md p-8 mb-8">
          <h2 className="text-3xl font-bold text-gray-800 mb-6 flex items-center">
            <span className="text-primary-600 mr-3">📋</span>
            How It Works
          </h2>
          
          <div className="space-y-6">
            {/* Step 1 */}
            <div className="flex">
              <div className="flex-shrink-0 w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center font-bold text-xl mr-4">
                1
              </div>
              <div>
                <h3 className="text-xl font-semibold text-gray-800 mb-2">Create Your Account</h3>
                <p className="text-gray-600">
                  Sign up with your email address and create a secure password. Your account keeps 
                  all your scan history safe and accessible whenever you need it.
                </p>
              </div>
            </div>

            {/* Step 2 */}
            <div className="flex">
              <div className="flex-shrink-0 w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center font-bold text-xl mr-4">
                2
              </div>
              <div>
                <h3 className="text-xl font-semibold text-gray-800 mb-2">Upload a Clear Image</h3>
                <p className="text-gray-600">
                  Take or upload a well-lit, focused photo of the skin area you want to analyze. 
                  You can drag and drop the image or click to browse from your device.
                </p>
              </div>
            </div>

            {/* Step 3 */}
            <div className="flex">
              <div className="flex-shrink-0 w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center font-bold text-xl mr-4">
                3
              </div>
              <div>
                <h3 className="text-xl font-semibold text-gray-800 mb-2">AI Analysis in Seconds</h3>
                <p className="text-gray-600">
                  Our advanced AI model analyzes your image against 23 different skin conditions. 
                  The process takes just a few seconds and uses millions of trained parameters.
                </p>
              </div>
            </div>

            {/* Step 4 */}
            <div className="flex">
              <div className="flex-shrink-0 w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center font-bold text-xl mr-4">
                4
              </div>
              <div>
                <h3 className="text-xl font-semibold text-gray-800 mb-2">View Your Results</h3>
                <p className="text-gray-600">
                  Get instant results showing the predicted condition with a confidence score. 
                  You'll also see the top 3 possible matches to give you a complete picture.
                </p>
              </div>
            </div>

            {/* Step 5 */}
            <div className="flex">
              <div className="flex-shrink-0 w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center font-bold text-xl mr-4">
                5
              </div>
              <div>
                <h3 className="text-xl font-semibold text-gray-800 mb-2">Track Your History</h3>
                <p className="text-gray-600">
                  All your scans are automatically saved to your dashboard. You can review past 
                  results, compare images over time, and track changes in your skin health.
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Guidelines Section */}
        <div className="bg-white rounded-lg shadow-md p-8 mb-8">
          <h2 className="text-3xl font-bold text-gray-800 mb-6 flex items-center">
            <span className="text-primary-600 mr-3">✅</span>
            Guidelines & Best Practices
          </h2>

          <div className="space-y-6">
            {/* Image Quality */}
            <div>
              <h3 className="text-xl font-semibold text-gray-800 mb-3 flex items-center">
                <span className="text-green-600 mr-2">📸</span>
                Taking Quality Photos
              </h3>
              <ul className="space-y-2 text-gray-600 ml-8">
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span>Use good lighting - natural daylight works best</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span>Keep the camera steady and focus on the affected area</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span>Take photos from a distance of 6-12 inches</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span>Avoid blurry, dark, or overexposed images</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span>Make sure the skin area fills most of the frame</span>
                </li>
              </ul>
            </div>

            {/* What to Upload */}
            <div>
              <h3 className="text-xl font-semibold text-gray-800 mb-3 flex items-center">
                <span className="text-blue-600 mr-2">🖼️</span>
                What to Upload
              </h3>
              <ul className="space-y-2 text-gray-600 ml-8">
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span>Clear photos of skin rashes, spots, or lesions</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span>Images showing the full extent of the affected area</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span>Close-up shots that show texture and details</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span>JPEG, PNG, or JPG format images (max 5MB)</span>
                </li>
              </ul>
            </div>

            {/* Understanding Results */}
            <div>
              <h3 className="text-xl font-semibold text-gray-800 mb-3 flex items-center">
                <span className="text-purple-600 mr-2">📊</span>
                Understanding Your Results
              </h3>
              <ul className="space-y-2 text-gray-600 ml-8">
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span><strong>Confidence Score:</strong> Shows how certain the AI is about the prediction (0-100%)</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span><strong>Higher scores (70%+):</strong> More reliable predictions</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span><strong>Lower scores (below 50%):</strong> Consider consulting a healthcare professional</span>
                </li>
                <li className="flex items-start">
                  <span className="text-primary-600 mr-2">•</span>
                  <span><strong>Top 3 predictions:</strong> Alternative possibilities to consider</span>
                </li>
              </ul>
            </div>

            {/* Important Reminders */}
            <div className="bg-yellow-50 border-l-4 border-yellow-400 p-4 rounded">
              <h3 className="text-xl font-semibold text-yellow-800 mb-3 flex items-center">
                <span className="mr-2">⚠️</span>
                Important Reminders
              </h3>
              <ul className="space-y-2 text-yellow-800 ml-6">
                <li className="flex items-start">
                  <span className="mr-2">•</span>
                  <span>This tool is for educational purposes and preliminary screening only</span>
                </li>
                <li className="flex items-start">
                  <span className="mr-2">•</span>
                  <span>Always consult a qualified dermatologist for proper diagnosis</span>
                </li>
                <li className="flex items-start">
                  <span className="mr-2">•</span>
                  <span>Do not use results as a substitute for professional medical advice</span>
                </li>
                <li className="flex items-start">
                  <span className="mr-2">•</span>
                  <span>Seek immediate medical attention for severe symptoms</span>
                </li>
              </ul>
            </div>
          </div>
        </div>

        {/* FAQ Section */}
        <div className="bg-white rounded-lg shadow-md p-8 mb-8">
          <h2 className="text-3xl font-bold text-gray-800 mb-6 flex items-center">
            <span className="text-primary-600 mr-3">❓</span>
            Frequently Asked Questions
          </h2>

          <div className="space-y-6">
            {/* FAQ 1 */}
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-2">
                How accurate is the AI prediction?
              </h3>
              <p className="text-gray-600">
                Our AI model has been trained on over 19,000 images and achieves high accuracy rates. 
                However, accuracy depends on image quality and lighting. The confidence score helps 
                you understand how reliable each prediction is. Always consult a dermatologist for 
                confirmation.
              </p>
            </div>

            {/* FAQ 2 */}
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-2">
                What skin conditions can DermaScan identify?
              </h3>
              <p className="text-gray-600">
                DermaScan can identify 23 different skin conditions including acne, eczema, psoriasis, 
                melanoma, fungal infections, viral infections, bacterial infections, and more. The full 
                list is displayed on your dashboard and in the results.
              </p>
            </div>

            {/* FAQ 3 */}
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-2">
                Is my data and images secure?
              </h3>
              <p className="text-gray-600">
                Yes! Your images and personal data are stored securely in encrypted databases. We follow 
                industry-standard security practices. Your data is only accessible to you through your 
                account and is never shared with third parties.
              </p>
            </div>

            {/* FAQ 4 */}
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-2">
                Can I delete my scan history?
              </h3>
              <p className="text-gray-600">
                Absolutely! You have full control over your data. Go to the History page and click 
                the delete button on any scan you want to remove. You can also manage all your data 
                from your dashboard.
              </p>
            </div>

            {/* FAQ 5 */}
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-2">
                What if I get a low confidence score?
              </h3>
              <p className="text-gray-600">
                Low confidence scores (below 50%) mean the AI is uncertain about the diagnosis. This 
                could be due to poor image quality, rare conditions, or overlapping symptoms. Try 
                uploading a clearer image, or better yet, consult a healthcare professional.
              </p>
            </div>

            {/* FAQ 6 */}
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-2">
                Can I use this for diagnosing serious conditions?
              </h3>
              <p className="text-gray-600">
                DermaScan is a screening tool, not a diagnostic tool. While it can identify potentially 
                serious conditions like melanoma, you must see a dermatologist immediately for any 
                suspicious lesions, moles that change appearance, or concerning symptoms.
              </p>
            </div>

            {/* FAQ 7 */}
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-2">
                How many images can I upload?
              </h3>
              <p className="text-gray-600">
                There's no limit! You can upload as many images as you need. Each scan is saved to 
                your history automatically, so you can track changes over time and compare different 
                areas or time periods.
              </p>
            </div>
          </div>
        </div>

        {/* Call to Action */}
        <div className="bg-gradient-to-r from-primary-500 to-primary-600 rounded-lg shadow-lg p-8 text-white text-center">
          <h2 className="text-2xl font-bold mb-4">Ready to Get Started?</h2>
          <p className="text-lg mb-6 opacity-90">
            Upload your first image and get instant AI-powered analysis
          </p>
          <Link
            to="/upload"
            className="inline-block bg-white text-primary-600 px-8 py-3 rounded-lg font-semibold hover:bg-gray-100 transition"
          >
            Upload Image Now
          </Link>
        </div>

        {/* Back to Dashboard */}
        <div className="text-center mt-8">
          <Link
            to="/dashboard"
            className="text-primary-600 hover:text-primary-700 font-medium"
          >
            ← Back to Dashboard
          </Link>
        </div>
        </div>
      </div>
      <Footer />
    </div>
  );
};

export default HowItWorks;
