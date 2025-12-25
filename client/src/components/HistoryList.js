import React from 'react';

/**
 * HistoryList Component
 * Displays list of prediction history records
 */
const HistoryList = ({ history, onDelete }) => {
  const formatDate = (dateString) => {
    const options = { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    };
    return new Date(dateString).toLocaleDateString(undefined, options);
  };

  if (!history || history.length === 0) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500 text-lg">No prediction history found</p>
        <p className="text-gray-400 text-sm mt-2">Upload an image to get started</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {history.map((item) => (
        <div
          key={item._id}
          className="bg-white rounded-lg shadow-md p-4 hover:shadow-lg transition"
        >
          <div className="flex items-start space-x-4">
            {/* Image Thumbnail */}
            <div className="flex-shrink-0">
              <img
                src={item.imageUrl}
                alt="Scan"
                className="w-24 h-24 object-cover rounded-lg border-2 border-gray-200"
              />
            </div>

            {/* Details */}
            <div className="flex-grow">
              <h3 className="text-lg font-semibold text-gray-800">
                {item.predictedDisease}
              </h3>
              <p className="text-sm text-gray-600 mt-1">
                Confidence: <span className="font-semibold text-primary-600">
                  {item.confidence.toFixed(2)}%
                </span>
              </p>
              <p className="text-xs text-gray-500 mt-2">
                {formatDate(item.createdAt)}
              </p>
            </div>

            {/* Delete Button */}
            <button
              onClick={() => onDelete(item._id)}
              className="flex-shrink-0 p-2 text-red-500 hover:bg-red-50 rounded-lg transition"
              title="Delete"
            >
              <svg
                className="w-5 h-5"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth="2"
                  d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
                />
              </svg>
            </button>
          </div>
        </div>
      ))}
    </div>
  );
};

export default HistoryList;
