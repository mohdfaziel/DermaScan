import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import ImageUploader from '../components/ImageUploader';
import Loader from '../components/Loader';
import axios from '../utils/axios';

/**
 * ImageUpload Page Component
 * Handles image upload and prediction request
 */
const ImageUpload = () => {
  const navigate = useNavigate();
  const [selectedFile, setSelectedFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleImageSelect = (file) => {
    setSelectedFile(file);
    setError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!selectedFile) {
      setError('Please select an image first');
      return;
    }

    setLoading(true);
    setError('');

    try {
      // Create FormData to send file
      const formData = new FormData();
      formData.append('image', selectedFile);

      // Upload image and get prediction
      const response = await axios.post('/predictions', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      // Navigate to result page with prediction data
      navigate('/result', {
        state: {
          prediction: response.data.predictedDisease,
          confidence: response.data.confidence,
          imageUrl: response.data.imageUrl,
        },
      });
    } catch (err) {
      setError(
        err.response?.data?.message || 
        'Failed to process image. Please try again.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-gray-50">
      <Navbar />

      <div className="container mx-auto px-4 py-8 flex items-center" style={{ minHeight: 'calc(100vh - 64px)' }}>
        <div className="max-w-2xl mx-auto w-full">
          {/* Header */}
          <div className="bg-white rounded-lg shadow-md p-6 mb-6">
            <h1 className="text-3xl font-bold text-gray-800 mb-2">
              Upload Skin Image
            </h1>
            <p className="text-gray-600">
              Upload a clear image of the affected skin area for AI analysis
            </p>
          </div>

          {/* Upload Form */}
          <div className="bg-white rounded-lg shadow-md p-6">
            {loading ? (
              <Loader message="Analyzing image... This may take a few moments" />
            ) : (
              <form onSubmit={handleSubmit} className="space-y-6">
                {/* Error Message */}
                {error && (
                  <div className="bg-red-50 border border-red-400 text-red-700 px-4 py-3 rounded">
                    {error}
                  </div>
                )}

                {/* Image Uploader Component */}
                <ImageUploader onImageSelect={handleImageSelect} />

                {/* Submit Button */}
                <button
                  type="submit"
                  disabled={!selectedFile || loading}
                  className="w-full bg-primary-600 text-white py-3 px-6 rounded-lg font-semibold hover:bg-primary-700 transition disabled:bg-gray-400 disabled:cursor-not-allowed"
                >
                  Analyze Image
                </button>
              </form>
            )}
          </div>

         
        </div>
      </div>
      <Footer />
    </div>
  );
};

export default ImageUpload;
