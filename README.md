# Walking Panda 3D - CSC1034 Portfolio Project

[![Python Version](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE.md)

A 3D interactive walking panda animation built with Python and Panda3D, demonstrating software engineering best practices and 3D graphics programming.


## 🎯 Project Highlights

- **Technologies:** Python 3.12, Panda3D, Git, argparse
- **Key Skills:** 3D Graphics Programming, CLI Development, Version Control, Dependency Management

## 📋 Features

### Core Functionality
- ✅ 3D walking panda animation with realistic movement
- ✅ Interactive 3D environment with rotating camera
- ✅ Customizable scene rendering and panda appearance
- ✅ Audio integration with looping background music
- ✅ Multi-panda scene support

### Command-Line Interface
Comprehensive CLI with multiple configuration options:
- Scale adjustment for panda models
- Background color customization
- Camera rotation control
- Panda color customization (RGBA)
- Second panda toggle
- Audio playback control

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository:**
```bash
git 
```

2. **Create a virtual environment:**
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### Usage

**Basic usage:**
```bash
python walking_panda.py
```

## 🎮 Command Line Options

### Stop Camera Rotation
```bash
python walking_panda.py --no-rotate
```

### Adjust Panda Scale
Set the scale of the panda (default: 1.0):
```bash
python walking_panda.py --scale 3.0
```

### Change Background Color
Set background color (options: grey, white, black, red, green, blue):
```bash
python walking_panda.py --background blue
```

### Add Second Panda
Enable a second panda in the scene:
```bash
python walking_panda.py --secondPanda
```

### Customize Panda Color
Set panda color in RGBA format (values between 0.0 and 1.0):
```bash
python walking_panda.py --pandaColour 0.345 0.149 0.541 1.0
```

### Enable Audio
Play background audio during animation:
```bash
python walking_panda.py --playAudio
```

### Combine Multiple Options
```bash
python walking_panda.py --no-rotate --scale 0.4 --background blue --secondPanda --pandaColour 0.345 0.149 0.541 1.0 --playAudio
```

## 📁 Project Structure

```
csc1034-walking-panda/
│
├── walking_panda/              # Main package
│   ├── __init__.py            # Package initializer
│   ├── cli.py                 # Command-line interface handler
│   └── panda.py               # Core WalkingPanda class
│
├── doc/                        # Documentation
│   └── Reflective-Report.md   # Development reflection
│
├── Audio.mp3                   # Background audio file
├── requirements.txt            # Python dependencies
├── walking_panda.py            # Main entry point
├── README.md                   # This file
├── LICENSE.md                  # License information
├── CODE_OF_CONDUCT.md          # Community guidelines
└── .gitignore                  # Git ignore rules
```

## 🛠️ Technical Implementation

### Software Engineering Practices
- **Version Control:** Git with meaningful commit messages
- **Dependency Management:** pip and virtual environments (venv)
- **Code Organization:** Modular design with separate CLI and logic layers
- **Documentation:** Comprehensive README and inline code comments
- **Configuration:** Command-line argument parsing with argparse

### Programming Concepts
- Object-oriented programming with Python classes
- 3D scene management and rendering
- Event-driven programming with task management
- Resource loading (models, textures, audio)
- Color space manipulation (RGBA)

## 📊 Skills Demonstrated

### Technical Skills
- Python programming (OOP, modules, packages)
- 3D graphics programming with Panda3D
- Command-line interface development
- Audio integration and playback
- Version control with Git

### Software Engineering
- Project structure and organization
- Dependency management
- Documentation best practices
- Code readability and maintainability
- Testing and debugging

## 📖 Learning Reflection

For a detailed reflection on the development process and tools learned, see the [Reflective Report](doc/Reflective-Report.md).

Key takeaways:
- Importance of IDE features for productivity
- Git workflows for version control
- Dependency isolation with virtual environments
- Professional documentation with Markdown

## 🎓 Academic Context

**Module:** CSC1034 - Software Engineering Principles  
**Institution:** Newcastle University  
**Academic Year:** 2024  
**Assessment Type:** Portfolio Project 1  

### Feedback Highlights
- ✅ Successfully completed all core requirements
- ✅ Excellent use of meaningful commit messages
- ✅ Well-structured code with good comments
- ✅ Effective use of Markdown documentation
- ✅ Multimedia implementation executed effectively

## 🚧 Future Enhancements

Potential improvements for continued learning:
- [ ] Add unit tests for core functionality
- [ ] Implement keyboard controls for real-time interaction
- [ ] Add more 3D models and environment variations
- [ ] Create a GUI configuration panel
- [ ] Add screenshot/video recording functionality
- [ ] Implement collision detection
- [ ] Add particle effects

## 📝 License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.

**Academic Work Notice:** This repository contains coursework submitted for assessment at Newcastle University. It is shared publicly for portfolio purposes. Current students should not copy this work for their own submissions.

## 👤 Author

**Meshal Alamhouj**
- GitHub: [@Meshal-ala](https://github.com/YourGitHubUsername)
- University: Newcastle University
- Program: Computer Science (Cybersecurity)

## 🙏 Acknowledgments

- **Newcastle University** - CSC1034 module and assignment specification
- **Carnegie Mellon University** - Panda3D library and documentation
- **Panda3D Community** - Tutorials and examples

---

**Note:** This is academic coursework shared for portfolio purposes only. If you are a current student, please write your own original code. Using this code for your submissions constitutes academic misconduct.

⭐ If you found this project interesting, please consider giving it a star!