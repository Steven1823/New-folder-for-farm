# 🚀 MavunoAI Setup Guide

## Quick Start

### Prerequisites
- Node.js 18+ (for React Native/Expo)
- Flutter 3.0+ (for mobile apps)
- Python 3.8+ (for backend)
- Git
- Android Studio / Xcode (for mobile development)

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/mavunoai.git
cd mavunoai
```

### 2. Backend Setup (Python FastAPI)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
Backend will run on `http://localhost:8000`

### 3. Mobile App Setup (Flutter)
```bash
cd mobile
flutter pub get
flutter run
```

### 4. Agent App Setup (Flutter)
```bash
cd agent_app
flutter pub get
flutter run
```

### 5. Docker Setup (Optional)
```bash
docker-compose up -d
```

## Project Structure

```
mavunoai/
├── mobile/                 # Flutter farmer app
│   ├── lib/
│   │   ├── screens/        # App screens
│   │   ├── widgets/        # Reusable components
│   │   ├── providers/      # State management
│   │   ├── models/         # Data models
│   │   └── services/       # API & database services
│   └── pubspec.yaml
├── agent_app/              # Flutter agent app
│   ├── lib/
│   │   ├── screens/        # Agent screens
│   │   ├── widgets/        # Agent components
│   │   └── providers/      # Agent state management
│   └── pubspec.yaml
├── backend/                # Python FastAPI backend
│   ├── api/                # API routes
│   ├── core/               # Configuration
│   ├── models/             # Database models
│   ├── services/           # Business logic
│   └── main.py
├── ussd/                   # USSD service
├── docker-compose.yml      # Docker configuration
├── README.md              # Project overview
├── HACKATHON_PITCH.md     # Hackathon presentation
└── SETUP_GUIDE.md         # This file
```

## Key Features

### 🌱 Farmer App (mobile/)
- **Offline-first design** with local SQLite database
- **Voice commands** in local languages
- **Weather forecasting** with AI predictions
- **Market price tracking** and buyer matching
- **Crop management** with growth tracking
- **Community features** for knowledge sharing

### 👨‍🌾 Agent App (agent_app/)
- **Farmer registration** and management
- **AI-powered insights** and recommendations
- **Cooperative dashboards** for group farming
- **Extension worker tools** for agricultural officers

### 🔧 Backend (backend/)
- **RESTful APIs** for data sync
- **AI/ML models** for predictions
- **USSD/IVR integration** for feature phones
- **Weather and market data** processing

## Development Workflow

### 1. Local Development
```bash
# Start backend
cd backend && python main.py

# Start mobile app
cd mobile && flutter run

# Start agent app
cd agent_app && flutter run
```

### 2. Testing
```bash
# Backend tests
cd backend && python -m pytest

# Mobile tests
cd mobile && flutter test

# Agent app tests
cd agent_app && flutter test
```

### 3. Building for Production
```bash
# Build mobile app
cd mobile && flutter build apk --release

# Build agent app
cd agent_app && flutter build apk --release

# Deploy backend
cd backend && docker build -t mavunoai-backend .
```

## Configuration

### Environment Variables
Create `.env` files in the backend directory:

```env
# Database
DATABASE_URL=sqlite:///./mavunoai.db

# API Keys
OPENWEATHER_API_KEY=your_openweather_api_key
AFRICASTALKING_API_KEY=your_africastalking_api_key
AFRICASTALKING_USERNAME=your_africastalking_username

# JWT
SECRET_KEY=your_secret_key
ALGORITHM=HS256
```

### Mobile App Configuration
Update API endpoints in `mobile/lib/services/api_service.dart`:
```dart
const String BASE_URL = 'http://localhost:8000';
```

## API Endpoints

### Weather
- `GET /api/weather/current/{location}` - Current weather
- `GET /api/weather/forecast/{location}` - Weather forecast
- `GET /api/weather/farming-advice/{location}` - AI farming advice

### Market
- `GET /api/market/prices/{location}` - Market prices
- `GET /api/market/forecast/{location}` - Price forecasts
- `GET /api/market/buyers/{location}` - Nearby buyers

### Crops
- `GET /api/crops/` - User's crops
- `POST /api/crops/` - Add new crop
- `PUT /api/crops/{id}` - Update crop
- `DELETE /api/crops/{id}` - Delete crop

### USSD
- `POST /api/ussd/callback` - USSD callback handler

## Offline Features

### Data Sync
- All data is stored locally in SQLite
- Automatic sync when connectivity returns
- Conflict resolution for concurrent edits
- Background sync with exponential backoff

### Voice Integration
- Speech-to-text for voice commands
- Text-to-speech for alerts and tips
- Multi-language support (English, Swahili, Hausa)

### P2P Sharing
- Bluetooth sharing for offline communities
- QR code sharing for data exchange
- File export/import for backup

## Testing

### Unit Tests
```bash
# Backend
cd backend && python -m pytest tests/

# Mobile
cd mobile && flutter test

# Agent
cd agent_app && flutter test
```

### Integration Tests
```bash
# Test offline functionality
# 1. Turn on airplane mode
# 2. Add/edit data
# 3. Turn off airplane mode
# 4. Verify sync
```

## Deployment

### Backend (AWS/DigitalOcean)
```bash
# Build Docker image
docker build -t mavunoai-backend .

# Deploy to cloud
docker run -p 8000:8000 mavunoai-backend
```

### Mobile Apps
```bash
# Android
flutter build apk --release

# iOS
flutter build ios --release
```

## Troubleshooting

### Common Issues

1. **Flutter build fails**
   - Run `flutter clean && flutter pub get`
   - Check Flutter version compatibility

2. **Backend won't start**
   - Check Python version (3.8+)
   - Install dependencies: `pip install -r requirements.txt`

3. **Database connection issues**
   - Check database URL in config
   - Ensure database file permissions

4. **API calls fail**
   - Check network connectivity
   - Verify API endpoints in configuration

### Getting Help
- Check the [README.md](README.md) for project overview
- Review [HACKATHON_PITCH.md](HACKATHON_PITCH.md) for business context
- Open an issue on GitHub for bugs
- Contact the development team

## Next Steps

1. **Complete the MVP** - Finish remaining features
2. **Add real APIs** - Connect to production weather/market APIs
3. **Deploy to cloud** - Set up production infrastructure
4. **User testing** - Test with real farmers
5. **Scale** - Expand to more countries

---

**Happy coding! 🌱🤖**
