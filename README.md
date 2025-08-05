# Amine Halitim - AI Student Portfolio

A beautiful, animated Flutter portfolio application showcasing AI projects and professional information for Amine Halitim, an AI student and developer.

## 🚀 Features

- **Animated Splash Screen**: Eye-catching entrance with smooth fade and scale animations
- **Modern UI Design**: Dark theme with gradient backgrounds and Material 3 design
- **Project Showcase**: Featured AI projects with animated cards
- **Contact Information**: Easy access to email, LinkedIn, and GitHub
- **Responsive Design**: Works seamlessly across different screen sizes
- **Cross-Platform**: Supports Android, iOS, Web, Windows, macOS, and Linux

## 📱 Screenshots

The app features:
- A stunning splash screen with the AI brain icon and loading animation
- A scrollable portfolio homepage with gradient app bar
- Animated project cards showcasing AI/ML work
- Contact dialog with professional information
- Bottom navigation for future sections

## 🛠️ Tech Stack

- **Framework**: Flutter 3.8.1+
- **Language**: Dart
- **UI**: Material Design 3 with custom theming
- **Animations**: Custom animation controllers and transitions
- **Architecture**: StatefulWidget with proper lifecycle management

## 📋 Project Structure

```
lib/
├── main.dart              # Main application entry point
│   ├── MyApp              # Root application widget
│   ├── SplashScreen       # Animated splash screen
│   ├── MyHomePage         # Main portfolio page
│   └── ProjectCard        # Project data model
```

## 🎨 Design Features

- **Color Scheme**: Purple-based gradient theme (#6C63FF primary)
- **Typography**: Inter font family for modern readability
- **Animations**: 
  - Splash screen fade and scale animations
  - Staggered project card animations
  - Smooth page transitions
- **Icons**: Material Icons with custom AI brain icon
- **Layout**: CustomScrollView with SliverAppBar for smooth scrolling

## 🚀 Getting Started

### Prerequisites

- Flutter SDK 3.8.1 or higher
- Dart SDK
- Android Studio / VS Code with Flutter extensions
- For web: Chrome browser
- For mobile: Android/iOS device or emulator

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd first_app
   ```

2. **Install dependencies**
   ```bash
   flutter pub get
   ```

3. **Run the application**
   
   For web (Chrome):
   ```bash
   flutter run -d chrome --web-port 8080
   ```
   
   For mobile:
   ```bash
   flutter run
   ```
   
   For desktop:
   ```bash
   flutter run -d windows  # or macos, linux
   ```

### Available Platforms

- ✅ **Web**: Runs in Chrome browser
- ✅ **Android**: Native Android app
- ✅ **iOS**: Native iOS app  
- ✅ **Windows**: Native Windows desktop app
- ✅ **macOS**: Native macOS desktop app
- ✅ **Linux**: Native Linux desktop app

## 📁 Project Details

### Featured Projects

The portfolio showcases three main AI project categories:

1. **Neural Networks** - Deep learning models for image recognition
2. **NLP Research** - Natural language processing applications  
3. **Computer Vision** - Object detection and tracking systems

### Contact Information

- **Email**: amine.halitim@example.com
- **LinkedIn**: linkedin.com/in/aminehalitim
- **GitHub**: github.com/aminehalitim

## 🔧 Development

### Key Dependencies

```yaml
dependencies:
  flutter: sdk
  cupertino_icons: ^1.0.8

dev_dependencies:
  flutter_test: sdk
  flutter_lints: ^5.0.0
```

### Code Structure

- **main.dart**: Contains all application logic in a single file
- **Animations**: Uses AnimationController for smooth transitions
- **State Management**: StatefulWidget with proper dispose methods
- **Responsive Design**: Adapts to different screen sizes

### Customization

To customize the portfolio:

1. **Update Personal Information**: Modify the name, title, and contact details in [`main.dart`](lib/main.dart:171)
2. **Add Projects**: Update the `_projects` list in [`MyHomePage`](lib/main.dart:217)
3. **Change Colors**: Modify the color scheme in [`MyApp`](lib/main.dart:16)
4. **Update Icons**: Change the brain icon or project icons as needed

## 🎯 Future Enhancements

- [ ] Add more portfolio sections (Education, About, Skills)
- [ ] Implement navigation between bottom nav items
- [ ] Add project detail pages
- [ ] Include resume/CV download functionality
- [ ] Add dark/light theme toggle
- [ ] Integrate with real project data/API
- [ ] Add animations for project interactions

## 📄 License

This project is created as a personal portfolio application. Feel free to use it as inspiration for your own portfolio.

## 🤝 Contributing

This is a personal portfolio project, but suggestions and improvements are welcome! Feel free to:

1. Fork the project
2. Create a feature branch
3. Make your changes
4. Submit a pull request

