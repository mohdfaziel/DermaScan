const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');
const path = require('path');
const Prediction = require('../models/Prediction');

/**
 * Prediction Controller
 * Handles image upload and ML prediction
 */

// Make prediction
exports.predict = async (req, res) => {
  try {
    // Check if file was uploaded
    if (!req.file) {
      return res.status(400).json({
        success: false,
        message: 'No image file uploaded',
      });
    }

    const imagePath = req.file.path;
    const imageUrl = `/uploads/${req.file.filename}`;

    // Create form data to send to ML service
    const formData = new FormData();
    formData.append('file', fs.createReadStream(imagePath));

    // Call ML service for prediction
    const mlResponse = await axios.post(
      `${process.env.ML_SERVICE_URL}/predict-image`,
      formData,
      {
        headers: {
          ...formData.getHeaders(),
        },
      }
    );

    const { predicted_class, confidence } = mlResponse.data;

    // Save prediction to database
    const prediction = new Prediction({
      userId: req.userId,
      imageUrl: imageUrl,
      predictedDisease: predicted_class,
      confidence: confidence,
    });

    await prediction.save();

    res.json({
      success: true,
      message: 'Prediction successful',
      predictedDisease: predicted_class,
      confidence: confidence,
      imageUrl: imageUrl,
      predictionId: prediction._id,
    });
  } catch (error) {
    console.error('Prediction error:', error);
    
    // Clean up uploaded file if prediction fails
    if (req.file) {
      fs.unlinkSync(req.file.path);
    }

    res.status(500).json({
      success: false,
      message: error.response?.data?.detail || 'Failed to process image',
    });
  }
};

// Get prediction history
exports.getHistory = async (req, res) => {
  try {
    const predictions = await Prediction.find({ userId: req.userId })
      .sort({ createdAt: -1 })
      .lean();

    res.json(predictions);
  } catch (error) {
    console.error('Get history error:', error);
    res.status(500).json({
      success: false,
      message: 'Failed to fetch history',
    });
  }
};

// Delete prediction from history
exports.deleteHistory = async (req, res) => {
  try {
    const { id } = req.params;

    // Find prediction and verify ownership
    const prediction = await Prediction.findOne({
      _id: id,
      userId: req.userId,
    });

    if (!prediction) {
      return res.status(404).json({
        success: false,
        message: 'Prediction not found',
      });
    }

    // Delete image file
    const imagePath = path.join(__dirname, '../../', prediction.imageUrl);
    if (fs.existsSync(imagePath)) {
      fs.unlinkSync(imagePath);
    }

    // Delete prediction from database
    await Prediction.deleteOne({ _id: id });

    res.json({
      success: true,
      message: 'Prediction deleted successfully',
    });
  } catch (error) {
    console.error('Delete history error:', error);
    res.status(500).json({
      success: false,
      message: 'Failed to delete prediction',
    });
  }
};
