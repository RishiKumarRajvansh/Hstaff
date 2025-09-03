import pyautogui
import time
import random
import os
from datetime import datetime
import threading
import signal
import sys

class ScreenshotTool:
    def __init__(self, output_folder="screenshots"):
        self.output_folder = output_folder
        self.running = True
        self.screenshot_count = 0
        
        # Create output folder if it doesn't exist
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
            
        # Disable pyautogui failsafe (optional)
        pyautogui.FAILSAFE = False
        
    def take_screenshot(self):
        """Take a screenshot and save it with timestamp"""
        try:
            # Get current timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Take screenshot
            screenshot = pyautogui.screenshot()
            
            # Generate filename
            self.screenshot_count += 1
            filename = f"screenshot_{self.screenshot_count}_{timestamp}.png"
            filepath = os.path.join(self.output_folder, filename)
            
            # Save screenshot
            screenshot.save(filepath)
            print(f"Screenshot saved: {filename}")
            
        except Exception as e:
            print(f"Error taking screenshot: {e}")
    
    def take_single_screenshot(self):
        """Take a single screenshot"""
        print("Taking screenshot...")
        self.take_screenshot()
    
    def start_monitoring(self):
        """Start the monitoring process"""
        print("Screenshot monitoring started!")
        print("Press Ctrl+C to stop...")
        print(f"Screenshots will be saved in: {os.path.abspath(self.output_folder)}")
        
        while self.running:
            try:
                # Take a single screenshot
                self.take_single_screenshot()
                
                # Wait for next screenshot (3-10 minutes with randomness)
                wait_minutes = random.randint(3, 10)
                wait_time = wait_minutes * 60  # Convert to seconds
                print(f"Next screenshot in {wait_minutes} minutes...")
                
                # Sleep in smaller chunks to allow for clean shutdown
                for _ in range(wait_time):
                    if not self.running:
                        break
                    time.sleep(1)
                    
            except KeyboardInterrupt:
                self.stop_monitoring()
                break
            except Exception as e:
                print(f"Error in monitoring loop: {e}")
                time.sleep(5)  # Wait a bit before retrying
    
    def stop_monitoring(self):
        """Stop the monitoring process"""
        self.running = False
        print("\nScreenshot monitoring stopped!")
        print(f"Total screenshots taken: {self.screenshot_count}")

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully"""
    print("\nReceived interrupt signal...")
    tool.stop_monitoring()
    sys.exit(0)

if __name__ == "__main__":
    # Set up signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    
    # Create and start the screenshot tool
    tool = ScreenshotTool()
    
    try:
        tool.start_monitoring()
    except KeyboardInterrupt:
        tool.stop_monitoring()
    except Exception as e:
        print(f"Unexpected error: {e}")
        tool.stop_monitoring()