# 🏛️ JanSahyog - Smart Civic Issue Management System

[![React](https://img.shields.io/badge/React-19.1.0-blue.svg)](https://react.dev/)
[![React Native](https://img.shields.io/badge/React%20Native-0.81.4-blue.svg)](https://reactnative.dev/)
[![Expo](https://img.shields.io/badge/Expo-SDK%2054-black.svg)](https://expo.dev/)
[![Firebase](https://img.shields.io/badge/Firebase-12.2.1-orange.svg)](https://firebase.google.com/)
[![Material-UI](https://img.shields.io/badge/Material--UI-7.3.2-blue.svg)](https://mui.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> A comprehensive full-stack civic governance platform that bridges the gap between citizens and local government, enabling efficient reporting, tracking, and resolution of municipal issues.

## 📋 Table of Contents

- [🌟 Overview](#-overview)
- [✨ Key Features](#-key-features)
- [🏗️ Architecture](#️-architecture)
- [🛠️ Tech Stack](#️-tech-stack)
- [🚀 Quick Start](#-quick-start)
- [⚙️ Installation](#️-installation)
- [🔧 Configuration](#-configuration)
- [📖 Usage Guide](#-usage-guide)
- [🗂️ Project Structure](#️-project-structure)
- [🧪 Testing](#-testing)
- [🐳 Docker & Deployment](#-docker--deployment)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

## 🌟 Overview

**JanSahyog** (Hindi: जनसहयोग, meaning "People's Cooperation") is a modern, scalable civic issue management system designed to revolutionize how citizens interact with local government. The platform consists of two main applications:

- **📱 Citizen Mobile App**: React Native/Expo app for issue reporting (located in `citizenapp_new`)
- **🖥️ Admin Web Portal**: React.js dashboard for government officials (located in `admin-portal`)

### Why JanSahyog?

- **🚀 Real-time Communication**: Instant notifications and updates
- **📊 Data-Driven Insights**: Comprehensive analytics and reporting
- **🌍 Offline-First**: Works without internet connectivity
- **🔒 Secure & Scalable**: Built with enterprise-grade security
- **🎯 User-Centric Design**: Intuitive interfaces for all user types

## ✨ Key Features

### 📱 Citizen Mobile App Features

| Feature | Description |
|---------|-------------|
| **🎯 Smart Issue Reporting** | Report civic issues with photos, GPS location, and detailed descriptions |
| **📍 Intelligent Location Detection** | Automatic GPS coordinates with reverse geocoding |
| **📷 Camera Integration** | Capture and attach photos as evidence |
| **🔄 Real-time Status Tracking** | Live updates on issue resolution progress |
| **💡 Offline Capability** | Report issues offline and sync when connected |
| **🔔 Push Notifications** | Instant alerts for status changes |
| **🏆 Gamification System** | Points and badges for active civic participation |
| **📊 Personal Dashboard** | Track your reported issues and impact |

### 🖥️ Admin Web Portal Features

| Feature | Description |
|---------|-------------|
| **📈 Analytics Dashboard** | Real-time insights with interactive charts and KPIs |
| **🗺️ Interactive Issue Map** | Geospatial visualization of all reported issues |
| **⚙️ Advanced Issue Management** | Bulk operations, filtering, and workflow automation |
| **🏢 Department Management** | Create, manage, and assign departments |
| **🤖 Auto-Assignment Engine** | Intelligent routing based on category and location |
| **📬 Communication Center** | Broadcast notifications to citizens |
| **👥 User Management** | Comprehensive user roles and permissions |
| **📊 Advanced Analytics** | Detailed reports, trends, and performance metrics |
| **📤 Export Capabilities** | CSV, PDF exports for reports and data |

### 🔧 Technical Features

- **⚡ Real-time Synchronization**: Firebase Firestore for instant data updates
- **☁️ Cloud Storage**: Secure image and document storage
- **🔐 Authentication & Authorization**: Multi-role user management
- **📱 Cross-platform Support**: iOS, Android, and Web
- **🌐 Progressive Web App Ready**: Service worker support for offline functionality
- **🔄 Automatic Sync**: Background synchronization of offline data
- **📈 Scalable Architecture**: Microservices-ready design

## 🏗️ Architecture

```mermaid
graph TB
    subgraph "Frontend Applications"
        A[Mobile App<br/>React Native/Expo]
        B[Admin Portal<br/>React.js/Material-UI]
    end
    
    subgraph "Backend Services"
        C[Firebase Auth<br/>Authentication]
        D[Firestore<br/>Database]
        E[Firebase Storage<br/>File Storage]
        F[Cloud Functions<br/>Serverless Logic]
    end
    
    subgraph "External Services"
        G[Expo Push Service<br/>Mobile Notifications]
        H[Firebase Cloud Messaging<br/>Web Notifications]
        I[OpenStreetMap<br/>Maps & Geocoding]
    end
    
    A --> C
    A --> D
    A --> E
    A --> G
    B --> C
    B --> D
    B --> E
    B --> H
    B --> I
    D --> F
```

### 📂 Monorepo Structure

```
jansahyog/
├── admin-portal/              # React.js Admin Dashboard
│   ├── src/
│   │   ├── components/        # Reusable UI components
│   │   ├── pages/            # Main application pages
│   │   ├── services/         # API services and business logic
│   │   ├── hooks/            # Custom React hooks
│   │   ├── contexts/         # React contexts for state management
│   │   └── utils/            # Utility functions and helpers
│   ├── public/               # Static assets
│   └── Dockerfile            # Docker configuration
├── citizenapp_new/           # React Native/Expo Mobile App
│   ├── app/                  # Expo Router based screens
│   ├── components/           # Reusable UI Components
│   ├── assets/               # Images, fonts, etc.
│   ├── constants/            # App constants
│   ├── hooks/                # Custom hooks
│   ├── app.json              # Expo configuration
│   └── package.json          # Dependencies
├── docs/                     # Documentation
├── docker-compose.yml        # Multi-container Docker setup
├── .github/                  # GitHub Actions CI/CD
└── README.md                 # This file
```

## 🛠️ Tech Stack

### Frontend Technologies
| Technology | Version | Purpose |
|------------|---------|---------|
| **React.js** | 19.1.1 | Admin portal frontend framework |
| **React Native** | 0.81.4 | Mobile app development framework |
| **Expo** | ~54.0.0 | React Native platform and tools |
| **Material-UI** | v7.3.2 | UI component library for admin portal |
| **Expo Router** | ~6.0.4 | Mobile app routing |
| **React Router** | v7.9.1 | Web app routing |
| **Recharts** | ^3.2.1 | Data visualization and charts |
| **React Leaflet** | ^5.0.0 | Interactive maps integration |

### Backend & Services
| Service | Purpose |
|---------|---------|
| **Firebase Authentication** | User management and authentication |
| **Firebase Firestore** | NoSQL real-time database |
| **Firebase Storage** | File and image storage |
| **Firebase Cloud Functions** | Serverless backend logic |
| **Expo Push Service** | Mobile push notifications |

## 🚀 Quick Start

### Prerequisites

Ensure you have the following installed:
- **Node.js** (v18+ recommended)
- **npm** or **yarn**
- **Git**
- **Expo CLI**: `npm install -g @expo/cli`
- **Firebase CLI**: `npm install -g firebase-tools`

### 1-Minute Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/jansahyog.git
cd jansahyog

# Setup admin portal
cd admin-portal
npm install
cp .env.example .env
# Configure your Firebase credentials in .env
npm start

# Setup mobile app (in another terminal)
cd ../citizenapp_new
npm install
# Configure Firebase
npx expo start
```

## ⚙️ Installation

### Detailed Setup Instructions

#### 1. Repository Setup
```bash
git clone https://github.com/yourusername/jansahyog.git
cd jansahyog
```

#### 2. Firebase Project Configuration
1. **Create Firebase Project**
   - Go to [Firebase Console](https://console.firebase.google.com)
   - Create a new project named "JanSahyog"
   - Enable Google Analytics (optional)

2. **Enable Firebase Services**
   ```bash
   # Login to Firebase
   firebase login
   
   # Initialize Firebase in your project
   firebase init
   ```
   Enable the following services:
   - ✅ Authentication
   - ✅ Firestore Database
   - ✅ Storage
   - ✅ Hosting

#### 3. Admin Portal Setup
```bash
cd admin-portal
npm install

# Create environment file
cat > .env << EOF
REACT_APP_FIREBASE_API_KEY=your_api_key_here
REACT_APP_FIREBASE_AUTH_DOMAIN=your_project_id.firebaseapp.com
REACT_APP_FIREBASE_PROJECT_ID=your_project_id
REACT_APP_FIREBASE_STORAGE_BUCKET=your_project_id.appspot.com
REACT_APP_FIREBASE_MESSAGING_SENDER_ID=your_sender_id
REACT_APP_FIREBASE_APP_ID=your_app_id
EOF

# Start development server
npm start
# Access at http://localhost:3000
```

#### 4. Mobile App Setup
```bash
cd citizenapp_new
npm install

# Start Expo development server
npx expo start

# Scan QR code with Expo Go app on your phone
```

## 🔧 Configuration

### Environment Variables

#### Admin Portal (.env)
```bash
# Firebase Configuration
REACT_APP_FIREBASE_API_KEY=AIza...
REACT_APP_FIREBASE_AUTH_DOMAIN=jansahyog-project.firebaseapp.com
REACT_APP_FIREBASE_PROJECT_ID=jansahyog-project
REACT_APP_FIREBASE_STORAGE_BUCKET=jansahyog-project.appspot.com
REACT_APP_FIREBASE_MESSAGING_SENDER_ID=123456789
REACT_APP_FIREBASE_APP_ID=1:123456789:web:abc...
```

#### Mobile App Configuration
See `app.json` for Expo configuration.

## 📖 Usage Guide

### For Citizens (Mobile App)

#### Reporting an Issue
1. **Open the App**: Launch JanSahyog on your mobile device
2. **Report Issue**:
   - Tap the "Report Issue" button
   - Take a photo or select from gallery
   - Auto-detect location or manually set
   - Choose issue category (Roads, Garbage, Water, etc.)
   - Submit the report

### For Administrators (Web Portal)

#### Dashboard Overview
- Access comprehensive analytics at `/dashboard`
- View key metrics: total issues, resolution rates, response times

## 🗂️ Project Structure

### Admin Portal Structure
```
admin-portal/
├── public/
├── src/
│   ├── components/        # UI components
│   ├── pages/            # Application pages
│   ├── services/         # API services
│   ├── firebase/         # Firebase config
│   ├── hooks/            # Custom hooks
│   └── App.js
├── .env
└── package.json
```

### Mobile App Structure
```
citizenapp_new/
├── app/                   # Expo Router screens & layout
├── components/            # Reusable UI Components
├── assets/                # Static assets
├── constants/             # App Constants
├── hooks/                 # Custom Hooks
├── scripts/               # Utility scripts
├── app.json              # Expo Config
└── package.json          # Dependencies
```

## 🧪 Testing

```bash
# Admin Portal Tests
cd admin-portal
npm test

# Mobile App Tests
cd citizenapp_new
npm test
```

## 🐳 Docker & Deployment

### Production Deployment

#### Firebase Hosting (Admin Portal)
```bash
cd admin-portal
npm run build
firebase deploy --only hosting
```

#### Expo Application Services (Mobile App)
```bash
cd citizenapp_new
eas build --platform all
eas submit --platform all
```

## 🤝 Contributing

We welcome contributions from the community!

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/your-feature-name`)
3. **Make your changes**
4. **Test your changes**
5. **Submit a Pull Request**

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.