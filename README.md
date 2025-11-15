# YOLO Attendance System

An advanced face recognition-based attendance system using YOLO for face detection and deep learning for accurate recognition.

## Features

- **Real-time Face Detection**: Using YOLO v8 for accurate face detection
- **High Accuracy Recognition**: 72% confidence threshold with quality checks
- **Enhanced Image Processing**: CLAHE, denoising, and face alignment
- **Continuous Detection**: Real-time face tracking
- **Excel Integration**: Automatic attendance sheet generation
- **Student Management**: Easy enrollment and database management

## Project Structure

```
yolo-attendance-system/
├── src/
│   ├── backend/          # Flask backend application
│   └── frontend/         # Web frontend
├── data/
│   ├── models/          # YOLO model files
│   ├── database/        # Student database
│   └── attendance/      # Generated Excel files
├── config/              # Configuration files
├── scripts/             # Utility scripts
├── tests/               # Test files
└── docs/                # Documentation
```

## Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Start the backend server:
   ```bash
   python src/backend/app.py
   ```

3. Open frontend in browser:
   ```
   http://localhost:5500/src/frontend/pages/index.html
   ```

## Enrollment

Add students using the enrollment script:
```bash
python src/backend/utils/enroll_student_alt.py --name "Student Name" --usn "USN123" --images "path/to/image.jpg"
```

## Configuration

Edit `config/settings/app_config.json` to modify:
- Confidence thresholds
- Server settings
- File paths
- Feature toggles

## Architecture

- **Backend**: Flask API with face recognition
- **Frontend**: HTML/JavaScript with real-time video
- **Database**: JSON for students, Pickle for encodings
- **Models**: YOLO v8 for face detection