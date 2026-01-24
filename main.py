#!/usr/bin/env python3
"""
Main entry point for Replit deployment
"""
import subprocess
import sys
import os

def main():
    # Change to backend directory
    os.chdir('backend')
    
    # Install dependencies
    print("Installing Python dependencies...")
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
    
    # Initialize database
    print("Initializing database...")
    subprocess.run([sys.executable, 'create_db.py'])
    
    # Start the server
    print("Starting GlitchResource-NG server...")
    subprocess.run([sys.executable, 'main.py'])

if __name__ == "__main__":
    main()