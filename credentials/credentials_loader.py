import os
import json
import xml.etree.ElementTree as ET
from PyQt5.QtWidgets import QMessageBox

def load_credentials():
    """
    Load credentials from JSON and XML files and merge them into a single dictionary.
    Returns: dict of structure {category: {username: password}}
    """
    base_dir = os.path.join(os.path.dirname(__file__), "..", "credentials")
    json_file = os.path.join(base_dir, "credentials.json")
    xml_file = os.path.join(base_dir, "credentials.xml")

    combined_creds = {}

    # --- Load JSON ---
    if os.path.exists(json_file):
        with open(json_file, "r") as f:
            json_creds = json.load(f)
            combined_creds.update(json_creds)

    # --- Load XML ---
    if os.path.exists(xml_file):
        tree = ET.parse(xml_file)
        root = tree.getroot()
        for cat in root.findall('category'):
            cat_name = cat.get('name')
            if cat_name not in combined_creds:
                combined_creds[cat_name] = {}
            for user in cat.findall('user'):
                username = user.find('username').text
                password = user.find('password').text
                combined_creds[cat_name][username] = password

    if not combined_creds:
        QMessageBox.critical(None, "Error", "No credentials found in JSON or XML")

    return combined_creds
