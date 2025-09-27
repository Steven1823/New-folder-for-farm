# 🌱 MavunoAI - AI-Powered Last-Mile Intelligence for African Farmers

## CHAI Hackathon Project

**MavunoAI** is an offline-first mobile application that empowers African smallholder farmers with predictive intelligence, market insights, and community support.

### 🎯 Key Features

- **Offline-First Design**: Works without internet, syncs when connected
- **Voice & USSD Support**: Accessible for low-literacy users and feature phones
- **AI-Powered Insights**: Weather forecasts, yield predictions, market matching
- **Community Hub**: P2P data sharing via Bluetooth/WiFi
- **Extension Worker Tools**: Agent app for agricultural officers

### 🛠 Tech Stack

- **Mobile**: Flutter (cross-platform)
- **Backend**: Python FastAPI
- **Database**: SQLite (offline) + PostgreSQL (cloud)
- **AI/ML**: TensorFlow Lite + scikit-learn
- **USSD**: Africa's Talking API
- **Deployment**: Firebase + AWS Lightsail

### 🌍 Target Markets

- Kenya 🇰🇪
- Nigeria 🇳🇬  
- Ghana 🇬🇭

### 🎨 Design Philosophy

- **Colors**: Green (#2E7D32), Brown (#8D6E63), Yellow (#FBC02D), Sky Blue (#29B6F6)
- **UX**: Simple, WhatsApp-like interface with voice-first design
- **Accessibility**: Icon-based navigation, voice commands, large text

### 📱 App Components

1. **MavunoAI Farmer App** - Main farmer interface
2. **Agent Assist App** - Extension worker tools
3. **Backend API** - AI models and data sync
4. **USSD Bridge** - Feature phone integration

### 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/your-org/mavunoai

# Setup mobile app
cd mobile
flutter pub get
flutter run

# Setup backend
cd ../backend
pip install -r requirements.txt
python main.py

# Setup USSD service
cd ../ussd
npm install
npm start
```

### 📊 Innovation Highlights

- **Predictive Analytics**: Weather & yield forecasting using satellite data
- **Market Intelligence**: Price predictions and buyer matching
- **Alternative Credit Scoring**: Based on farming patterns and mobile money
- **Community Resilience**: P2P data sharing for offline communities
- **Inclusive Design**: Works for all literacy levels and device types

### 🏆 Hackathon Goals

- ✅ **Viability**: Offline-first, telco integration, community hubs
- ✅ **Innovation**: AI predictions, market matching, credit scoring
- ✅ **Inclusion**: Feature phone support, voice UX, cooperatives
- ✅ **Design**: Farm-friendly colors, intuitive interface

---

*Built with ❤️ for African farmers by the CHAI Hackathon team*
