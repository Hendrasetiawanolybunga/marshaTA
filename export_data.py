"""
Data Export Script for Production Deployment

This script helps export essential data (Gejala and Aturan) 
that should be preserved when moving to production.
"""

import os
import django
from django.core.management import execute_from_command_line
import sys

def export_essential_data():
    """Export essential data for production deployment"""
    print("Exporting essential data for production...")
    
    # Export Gejala and Aturan data
    os.system("python manage.py dumpdata core.Gejala core.Aturan --output=essential_data.json --indent=2")
    print("✓ Essential data exported to essential_data.json")
    
    # Export all data except permissions and contenttypes
    os.system("python manage.py dumpdata --exclude auth.permission --exclude contenttypes --output=full_data.json --indent=2")
    print("✓ Full data exported to full_data.json (excludes permissions and contenttypes)")
    
    print("\nDeployment Instructions:")
    print("1. Upload the JSON files to your PythonAnywhere account")
    print("2. After deploying your project, run: python manage.py loaddata essential_data.json")
    print("3. For complete data restore: python manage.py loaddata full_data.json")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    export_essential_data()