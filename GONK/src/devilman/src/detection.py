#!/usr/bin/env python3
"""
Lightweight human detection script for Raspberry Pi
Uses YOLOv11n NCNN model with PiCamera2
"""

import time
from picamera2 import Picamera2
from ultralytics import YOLO

def main():
    # Initialize the camera
    print("Initializing PiCamera2...")
    picam2 = Picamera2()
    
    # Configure camera for optimal performance
    config = picam2.create_preview_configuration(
        main={"size": (640, 480), "format": "RGB888"}
    )
    picam2.configure(config)
    picam2.start()
    
    # Allow camera to warm up
    time.sleep(2)
    print("Camera ready!")
    
    # Load YOLOv11n NCNN model
    print("Loading YOLOv11n NCNN model...")
    model = YOLO("./yolo11n_ncnn_model")  # Path to your NCNN model
    print("Model loaded!")
    
    # Detection settings
    confidence_threshold = 0.8
    person_class_id = 0  # COCO dataset class ID for 'person'
    
    # Movement tracking
    previous_positions = {}  # Track previous positions by detection ID
    movement_threshold = 20  # Minimum pixel movement to register direction change
    
    print("\nStarting human detection...")
    print("Press Ctrl+C to stop\n")
    
    try:
        frame_count = 0
        detection_count = 0
        
        while True:
            # Capture frame
            frame = picam2.capture_array()
            frame_count += 1
            
            # Run inference
            results = model(frame, verbose=False, conf=confidence_threshold)
            
            # Check for human detections
            humans_detected = 0
            current_positions = {}
            
            for result in results:
                boxes = result.boxes
                for i, box in enumerate(boxes):
                    class_id = int(box.cls[0])
                    confidence = float(box.conf[0])
                    
                    if class_id == person_class_id:
                        humans_detected += 1
                        detection_count += 1
                        
                        # Get bounding box coordinates
                        x1, y1, x2, y2 = box.xyxy[0].tolist()
                        
                        # Calculate center of bounding box
                        center_x = (x1 + x2) / 2
                        center_y = (y1 + y2) / 2
                        
                        # Track movement
                        detection_id = i  # Simple ID based on detection order
                        movement_msg = ""
                        
                        if detection_id in previous_positions:
                            prev_x, prev_y = previous_positions[detection_id]
                            delta_x = center_x - prev_x
                            
                            if abs(delta_x) > movement_threshold:
                                if delta_x > 0:
                                    movement_msg = "→ MOVING RIGHT"
                                else:
                                    movement_msg = "← MOVING LEFT"
                        
                        # Store current position
                        current_positions[detection_id] = (center_x, center_y)
                        
                        print(f"[HUMAN DETECTED] "
                              f"Frame: {frame_count} | "
                              f"Confidence: {confidence:.2f} | "
                              f"Position: ({int(x1)}, {int(y1)}) - ({int(x2)}, {int(y2)}) "
                              f"{movement_msg}")
            
            # Update previous positions for next frame
            previous_positions = current_positions
            
            # Summary message if multiple humans detected
            if humans_detected > 1:
                print(f"[ALERT] {humans_detected} humans detected in frame {frame_count}!")
            
            # Small delay to prevent overwhelming the terminal
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n\nStopping detection...")
        print(f"\nSession Summary:")
        print(f"Total frames processed: {frame_count}")
        print(f"Total human detections: {detection_count}")
    
    finally:
        # Cleanup
        picam2.stop()
        print("Camera stopped. Goodbye!")

if __name__ == "__main__":
    main()