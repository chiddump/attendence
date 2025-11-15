# YOLOv8 Face Recognition Attendance System - Setup Instructions

## Quick Start Guide (Windows)

### 1. Project Structure Created ✓
```
yolo-attendance-system/
├── backend/
│   ├── app_alt.py              # Flask server (OpenCV version)
│   ├── enroll_student_alt.py   # Student enrollment (OpenCV version)
│   ├── generate_template.py    # Excel template generator
│   └── data/                   # Storage directory
├── frontend/
│   └── index.html              # Web interface
├── requirements_alt.txt        # Dependencies (no face_recognition)
└── README.md                   # Documentation
```

### 2. Dependencies Installed ✓
All required packages have been installed using `requirements_alt.txt`.

### 3. Excel Template Generated ✓
Attendance template created at: `backend/data/attendance.xlsx`

### 4. Server Running ✓
Flask server is running on: `http://127.0.0.1:5000`

## Next Steps

### 5. Enroll Students
You need to enroll students before using the system. First, create some sample face images or use existing photos.

```bash
# Example enrollment command
cd backend
python enroll_student_alt.py --name "John Doe" --usn "1RN23CS001" --images path/to/john1.jpg path/to/john2.jpg
```

### 6. Open Frontend
Open `frontend/index.html` in your web browser:
- Navigate to: `C:\Users\chida\CascadeProjects\yolo-attendance-system\frontend\index.html`
- Or double-click the file

### 7. Test the System
1. Allow webcam access when prompted
2. Click "Start Auto Capture"
3. The system will detect faces and mark attendance
4. Download/edit the Excel sheet as needed

## System Features

✅ **Real-time Face Detection**: Uses YOLOv8 for fast face detection
✅ **Face Recognition**: OpenCV-based face recognition (no dlib dependency)
✅ **Excel Integration**: Automatic attendance marking in Excel sheets
✅ **Web Interface**: Live webcam feed with controls
✅ **Excel Editing**: Download, edit, and upload attendance sheets
✅ **Multi-face Support**: Can recognize multiple faces simultaneously

## API Endpoints

- `POST /recognize` - Face recognition and attendance marking
- `GET /download_excel` - Download attendance Excel file
- `POST /upload_excel` - Upload edited Excel file  
- `GET /students` - Get list of enrolled students

## File Locations

- Student encodings: `backend/data/encodings.pkl`
- Student metadata: `backend/data/students.json`
- Attendance sheet: `backend/data/attendance.xlsx`

## Troubleshooting

**If webcam doesn't work:**
- Check browser permissions
- Try a different browser (Chrome/Firefox recommended)

**If face recognition is poor:**
- Ensure good lighting
- Use clear, front-facing photos for enrollment
- Add multiple enrollment images per student

**If server stops:**
- Restart with: `cd backend && python app_alt.py`

## Advanced Options

- Adjust face recognition threshold in `app_alt.py` (line ~100)
- Modify class schedule in `generate_template.py`
- Change capture interval in frontend interface

The system is now ready for use!
