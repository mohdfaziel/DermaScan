const express = require('express');
const router = express.Router();
const predictionController = require('../controllers/predictionController');
const authMiddleware = require('../middleware/auth');
const upload = require('../middleware/upload');

/**
 * Prediction Routes
 * All routes are protected and require authentication
 */

// POST /api/predictions - Upload image and get prediction
router.post(
  '/',
  authMiddleware,
  upload.single('image'),
  predictionController.predict
);

// GET /api/predictions/history - Get prediction history
router.get('/', authMiddleware, predictionController.getHistory);

// DELETE /api/predictions/:id - Delete prediction from history
router.delete('/:id', authMiddleware, predictionController.deleteHistory);

module.exports = router;
