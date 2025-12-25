# DermaScan - AI Based Skin Disease Prediction System

A full-stack MERN application with Machine Learning integration for predicting skin diseases from images.

## 🚀 Features

- **User Authentication**: JWT-based secure login and registration
- **Image Upload**: Upload or capture skin images
- **AI Prediction**: Real-time skin disease classification using CNN
- **Prediction History**: View and manage past predictions
- **Responsive UI**: Modern interface with Tailwind CSS
- **Secure API**: Protected routes with JWT authentication

## 📋 Tech Stack

### Frontend
- React.js (JavaScript)
- Tailwind CSS
- Axios
- React Router DOM

### Backend
- Node.js
- Express.js
- MongoDB with Mongoose
- JWT Authentication
- Multer (file uploads)

### ML Service
- Python
- TensorFlow/Keras
- FastAPI
- CNN Model for classification

## 🗂️ Project Structure

```
DermaScan/
├── client/                 # React frontend
│   ├── public/
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── pages/          # Page components
│   │   ├── utils/          # Utility functions
│   │   ├── App.js
│   │   └── index.js
│   ├── package.json
│   └── tailwind.config.js
│
├── server/                 # Node.js backend
│   ├── src/
│   │   ├── controllers/    # Route controllers
│   │   ├── models/         # MongoDB models
│   │   ├── routes/         # API routes
│   │   ├── middleware/     # Custom middleware
│   │   └── server.js       # Entry point
│   ├── uploads/            # Uploaded images
│   └── package.json
│
├── ml_service/             # Python ML service
│   ├── models/             # Trained models
│   ├── utils/              # Helper functions
│   ├── app.py              # FastAPI app
│   ├── train_model.py      # Model training script
│   └── requirements.txt
│
└── dataset/                # Training dataset
    ├── train/
    └── test/
```

## 🛠️ Installation & Setup

### Prerequisites

- Node.js (v16 or higher)
- Python (3.8 or higher)
- MongoDB (local or Atlas)
- npm or yarn

### 1. Clone the Repository

```powershell
git clone <repository-url>
cd DermaScan
```

### 2. Setup Backend (Node.js)

```powershell
cd server
npm install

# Create .env file from example
Copy-Item .env.example .env

# Edit .env file with your configurations:
# - MONGODB_URI (your MongoDB connection string)
# - JWT_SECRET (your secret key)
# - ML_SERVICE_URL (http://localhost:8000)
```

### 3. Setup Frontend (React)

```powershell
cd ../client
npm install

# Create .env file from example
Copy-Item .env.example .env

# Edit .env if needed (default: http://localhost:5000/api)
```

### 4. Setup ML Service (Python)

```powershell
cd ../ml_service

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Create .env file from example
Copy-Item .env.example .env
```

### 5. Train the ML Model

**Important**: Train the model before starting the ML service.

```powershell
# Make sure you're in ml_service directory with activated venv
python train_model.py
```

This will:
- Load images from `../dataset/train` and `../dataset/test`
- Train a CNN model
- Save the model to `./models/skin_disease_model.h5`
- Save class names to `./models/class_names.json`

**Note**: Training may take 30-60 minutes depending on your hardware.

### 6. Setup MongoDB

**Option A: Local MongoDB**
```powershell
# Make sure MongoDB is running
# Update server/.env with: MONGODB_URI=mongodb://localhost:27017/dermascan
```

**Option B: MongoDB Atlas**
```powershell
# Create a free cluster at https://www.mongodb.com/cloud/atlas
# Get connection string and update server/.env
# Example: MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/dermascan
```

## 🚀 Running the Application

You need to run all three services simultaneously in different terminal windows.

### Terminal 1: Start Backend Server

```powershell
cd server
npm start
# Server runs on http://localhost:5000
```

For development with auto-reload:
```powershell
npm run dev
```

### Terminal 2: Start ML Service

```powershell
cd ml_service
.\venv\Scripts\Activate.ps1
python app.py
# ML Service runs on http://localhost:8000
# API docs: http://localhost:8000/docs
```

### Terminal 3: Start Frontend

```powershell
cd client
npm start
# React app runs on http://localhost:3000
```

## 📱 Usage

1. **Register/Login**: Create an account or login
2. **Upload Image**: Go to Upload page and select a skin image
3. **Get Prediction**: Click "Analyze Image" to get AI prediction
4. **View Results**: See predicted disease with confidence score
5. **Check History**: View all past predictions in History page
6. **Delete Records**: Remove unwanted history entries

## 🔑 API Endpoints

### Authentication Routes
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/user` - Get current user (protected)

### Prediction Routes
- `POST /api/predict` - Upload image and get prediction (protected)
- `GET /api/history` - Get prediction history (protected)
- `DELETE /api/history/:id` - Delete history entry (protected)

### ML Service Routes
- `POST /predict-image` - Predict disease from image
- `GET /health` - Health check

## 🗄️ Database Schema

### User Collection
```javascript
{
  name: String,
  email: String (unique),
  password: String (hashed),
  createdAt: Date
}
```

### Prediction Collection
```javascript
{
  userId: ObjectId (ref: User),
  imageUrl: String,
  predictedDisease: String,
  confidence: Number,
  createdAt: Date
}
```

## 🧠 ML Model Details

- **Architecture**: Custom CNN with 4 convolutional blocks
- **Input Size**: 224x224x3
- **Output**: 23 disease classes (based on dataset)
- **Training**: Data augmentation, dropout, batch normalization
- **Metrics**: Accuracy, Top-3 Accuracy
- **Framework**: TensorFlow/Keras

### Model Architecture Summary
```
Conv2D(32) -> BatchNorm -> Conv2D(32) -> BatchNorm -> MaxPool -> Dropout
Conv2D(64) -> BatchNorm -> Conv2D(64) -> BatchNorm -> MaxPool -> Dropout
Conv2D(128) -> BatchNorm -> Conv2D(128) -> BatchNorm -> MaxPool -> Dropout
Conv2D(256) -> BatchNorm -> Conv2D(256) -> BatchNorm -> MaxPool -> Dropout
Flatten -> Dense(512) -> BatchNorm -> Dropout -> Dense(256) -> Dense(23)
```

## 🔒 Security Features

- Password hashing with bcryptjs
- JWT token authentication
- Protected API routes
- File type validation
- File size limits (5MB)
- CORS configuration
- Input validation

## 🐛 Troubleshooting

### Backend Issues

**MongoDB connection failed**
```
- Check MongoDB is running
- Verify MONGODB_URI in server/.env
- Check network/firewall settings
```

**Port already in use**
```powershell
# Change PORT in server/.env or kill the process
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### ML Service Issues

**Model not found**
```
- Make sure you ran train_model.py first
- Check MODEL_PATH in ml_service/.env
- Verify models/ directory exists
```

**Python packages error**
```powershell
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Frontend Issues

**API connection failed**
```
- Verify backend is running on port 5000
- Check REACT_APP_API_URL in client/.env
- Check browser console for CORS errors
```

## 📊 Dataset Information

The dataset contains 23 skin disease categories:
1. Acne and Rosacea Photos
2. Actinic Keratosis Basal Cell Carcinoma and other Malignant Lesions
3. Atopic Dermatitis Photos
4. Bullous Disease Photos
5. Cellulitis Impetigo and other Bacterial Infections
6. Eczema Photos
7. Exanthems and Drug Eruptions
8. Hair Loss Photos Alopecia and other Hair Diseases
9. Herpes HPV and other STDs Photos
10. Light Diseases and Disorders of Pigmentation
11. Lupus and other Connective Tissue diseases
12. Melanoma Skin Cancer Nevi and Moles
13. Nail Fungus and other Nail Disease
14. Poison Ivy Photos and other Contact Dermatitis
15. Psoriasis pictures Lichen Planus and related diseases
16. Scabies Lyme Disease and other Infestations and Bites
17. Seborrheic Keratoses and other Benign Tumors
18. Systemic Disease
19. Tinea Ringworm Candidiasis and other Fungal Infections
20. Urticaria Hives
21. Vascular Tumors
22. Vasculitis Photos
23. Warts Molluscum and other Viral Infections

## ⚠️ Disclaimer

This application is for educational and research purposes only. The AI predictions should NOT be used as a substitute for professional medical diagnosis. Always consult a qualified dermatologist for accurate diagnosis and treatment.

## 📝 Environment Variables

### Server (.env)
```
PORT=5000
MONGODB_URI=mongodb://localhost:27017/dermascan
JWT_SECRET=your_secure_secret_key
ML_SERVICE_URL=http://localhost:8000
NODE_ENV=development
```

### Client (.env)
```
REACT_APP_API_URL=http://localhost:5000/api
```

### ML Service (.env)
```
ML_SERVICE_PORT=8000
MODEL_PATH=./models/skin_disease_model.h5
DATASET_PATH=../dataset
IMAGE_SIZE=224
```

## 🚢 Deployment

### Backend (Node.js)
- Deploy to Heroku, Railway, or DigitalOcean
- Set environment variables
- Use MongoDB Atlas for database

### Frontend (React)
- Build: `npm run build`
- Deploy to Vercel, Netlify, or GitHub Pages
- Update API URL for production

### ML Service (Python)
- Deploy to Heroku, Railway, or AWS
- Use gunicorn for production
- Set MODEL_PATH correctly

## 📚 Additional Resources

- [React Documentation](https://react.dev/)
- [Express.js Guide](https://expressjs.com/)
- [MongoDB Manual](https://docs.mongodb.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [TensorFlow Guide](https://www.tensorflow.org/guide)

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

DermaScan - AI-Based Skin Disease Prediction System

---

**Built with ❤️ using MERN Stack + Machine Learning**
