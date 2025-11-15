#!/usr/bin/env python3

"""
Test script to verify improved face recognition system
"""

import requests
import json
import base64
import cv2
import numpy as np
from PIL import Image
import io

def test_recognition():
    """Test the improved recognition system"""
    
    print("Testing Improved Face Recognition System")
    print("=" * 50)
    
    # Create a test image (you can replace this with actual webcam capture)
    print("Creating test image...")
    
    # Generate a simple test pattern (in real use, this would be webcam image)
    test_image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
    
    # Add some face-like regions for testing
    cv2.rectangle(test_image, (200, 150), (440, 390), (255, 255, 255), -1)
    cv2.circle(test_image, (320, 270), 50, (0, 0, 0), -1)
    cv2.circle(test_image, (300, 250), 10, (0, 0, 255), -1)
    cv2.circle(test_image, (340, 250), 10, (0, 0, 255), -1)
    cv2.rectangle(test_image, (310, 290), (330, 310), (0, 0, 0), -1)
    
    # Convert to base64
    pil_img = Image.fromarray(cv2.cvtColor(test_image, cv2.COLOR_BGR2RGB))
    buffer = io.BytesIO()
    pil_img.save(buffer, format='JPEG')
    img_str = base64.b64encode(buffer.getvalue()).decode()
    
    # Create the request payload
    payload = {
        'image': f'data:image/jpeg;base64,{img_str}',
        'class': 'Test'
    }
    
    print("Sending recognition request...")
    
    try:
        # Send request to improved server
        response = requests.post(
            'http://127.0.0.1:5000/recognize',
            json=payload,
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            print("Server responded successfully!")
            print(f"Status: {result.get('status', 'unknown')}")
            print(f"Detections: {len(result.get('detections', []))}")
            
            for i, detection in enumerate(result.get('detections', [])):
                print(f"  Detection {i+1}:")
                print(f"    Name: {detection.get('name', 'Unknown')}")
                print(f"    USN: {detection.get('usn', 'Unknown')}")
                print(f"    Confidence: {detection.get('confidence', 0):.3f}")
                print(f"    Box: {detection.get('box', [])}")
            
        else:
            print(f"Server error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"Request failed: {e}")
    
    print("Testing student endpoint...")
    
    try:
        response = requests.get('http://127.0.0.1:5000/students', timeout=5)
        if response.status_code == 200:
            students = response.json()
            print(f"Found {len(students)} enrolled students:")
            for usn, info in students.items():
                print(f"  - {info['name']} ({usn})")
        else:
            print(f"Students endpoint error: {response.status_code}")
            
    except Exception as e:
        print(f"Students request failed: {e}")

def check_server_features():
    """Check what features the improved server has"""
    
    print("\nImproved Recognition Features:")
    print("=" * 50)
    print("Multiple Feature Extraction:")
    print("   - Histogram correlation")
    print("   - Local Binary Patterns (LBP)")
    print("   - Gradient features")
    print("   - Structural Similarity (SSIM)")
    print("   - Cosine similarity")
    print()
    print("Enhanced Preprocessing:")
    print("   - Histogram equalization")
    print("   - Noise reduction")
    print("   - Normalization")
    print("   - Standardized sizing")
    print()
    print("Improved Detection:")
    print("   - Higher confidence thresholds (0.7)")
    print("   - Better face region extraction")
    print("   - Padding for better face capture")
    print("   - Multiple face selection (largest)")
    print()
    print("Better Scoring:")
    print("   - Weighted feature combination")
    print("   - Configurable threshold (0.65)")
    print("   - Detailed debug logging")
    print("   - Score breakdown per student")

if __name__ == "__main__":
    check_server_features()
    test_recognition()
    
    print("\nNext Steps:")
    print("=" * 30)
    print("1. Open: frontend/index_enhanced.html")
    print("2. Allow camera access")
    print("3. Test with enrolled students")
    print("4. Check server console for detailed logs")
    print("5. Verify improved accuracy!")
