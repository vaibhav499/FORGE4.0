# FORGE 4.0 — AI-Powered Fitness & Wellness Platform

<p align="center">
  <strong>Train smarter. Track progress. Build consistency.</strong>
</p>

<p align="center">
  An intelligent fitness and wellness platform designed to bring workout management, nutrition tracking, fitness analytics, and AI-powered assistance into one experience.
</p>

---

## Overview

**FORGE 4.0** is a fitness and wellness web application designed to help users manage their fitness journey through personalized workout management, nutrition tracking, body-weight monitoring, progress analytics, and intelligent fitness assistance.

The platform combines a centralized dashboard with specialized modules to help users monitor their activity, organize fitness routines, and make more informed decisions about their wellness goals.

## Features

- **Dashboard** — Centralized overview of fitness activity and personal progress.
- **Workout Management** — Organize workouts and manage training routines.
- **AI Fitness Coach** — Intelligent fitness assistance and guidance.
- **Nutrition Tracking** — Manage diet and nutrition-related information.
- **Progress Analytics** — Visualize fitness data and track trends.
- **Weight Tracking** — Monitor body-weight changes over time.
- **Workout History** — Review previous training activity.
- **Workout Timer** — Support workout timing and session management.
- **User Profile** — Personal fitness information and profile management.
- **Settings** — Manage application preferences.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web application interface |
| Firebase | Backend infrastructure |
| Firestore | Cloud database |
| AI Integration | Intelligent fitness assistance |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
FORGE4.0_UI/
│
├── app.py
├── auth.py
├── components.py
├── dashboard.py
├── firebase_config.py
├── styles.py
├── utils.py
├── start_forge.command
│
├── assets/
│   ├── background.jpg
│   └── logo.png
│
├── pages/
│   ├── analytics.py
│   ├── coach.py
│   ├── diet.py
│   ├── history.py
│   ├── profile.py
│   ├── settings.py
│   ├── timer.py
│   ├── weight.py
│   └── workout.py
│
├── services/
│   ├── ai_service.py
│   ├── analytics_service.py
│   ├── context_service.py
│   ├── diet_service.py
│   ├── history_service.py
│   ├── profile_service.py
│   ├── settings_service.py
│   ├── weight_service.py
│   └── workout_service.py
│
├── tests/
│   ├── test_ai.py
│   └── test_firebase.py
│
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+ (recommended; verify your project's actual version)
- Git
- Firebase project with Firestore configured
- Required AI service credentials, if AI features are enabled

### 1. Clone the repository

```bash
git clone https://github.com/vaibhav499/FORGE4.0.git
cd FORGE4.0
```

### 2. Create a virtual environment

```bash
python3 -m venv forge_env
```

Activate it:

**macOS / Linux**

```bash
source forge_env/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> A `requirements.txt` file must be included in the repository for this step.

### 4. Configure Firebase

Place your Firebase service account credentials in the project directory:

```text
serviceAccountKey.json
```

Ensure the credential file is excluded from Git using `.gitignore`.

### 5. Run the application

```bash
streamlit run app.py
```

The application should open in your browser at the local Streamlit address.

## Security

FORGE 4.0 uses Firebase credentials to connect to its backend services.

- Never upload Firebase service account credentials.
- Keep private keys and API secrets out of version control.
- Use environment variables or secure secrets management for sensitive configuration.
- Review `.gitignore` before committing changes.

## Testing

The project includes test modules for AI and Firebase-related functionality.

Run tests using:

```bash
pytest
```

## Future Improvements

- [ ] Live hosted demo
- [ ] Enhanced AI-driven personalization
- [ ] Advanced workout recommendations
- [ ] Expanded fitness analytics
- [ ] Improved mobile responsiveness
- [ ] Automated testing and CI/CD
- [ ] More comprehensive documentation

## Author

**Vaibhav Jain**

B.Tech Computer Science | Developer | AI & Software Projects

GitHub: [@vaibhav499](https://github.com/vaibhav499)

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>FORGE 4.0 — Consistency creates strength.</strong>
</p># FORGE4.0
AI-powered fitness and wellness platform featuring workout management, nutrition tracking, progress analytics, and intelligent assistance.
