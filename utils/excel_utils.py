import pandas as pd
import os
from datetime import datetime

class ExcelUtils:
    @staticmethod
    def append_user_to_excel(file_path, user_data):
        """
        Appends a dictionary of user data to an Excel file.
        Creates the file if it doesn't exist.
        """
        # Ensure the directory exists
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        # Add a timestamp
        user_data['Registration_Date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        df_new = pd.DataFrame([user_data])
        
        if os.path.exists(file_path):
            try:
                # Load existing data
                df_existing = pd.read_excel(file_path)
                # Concatenate with new data
                df_final = pd.concat([df_existing, df_new], ignore_index=True)
            except Exception as e:
                print(f"Error reading existing Excel: {e}. Starting fresh.")
                df_final = df_new
        else:
            df_final = df_new
            
        # Save back to Excel
        df_final.to_excel(file_path, index=False)
        print(f"User {user_data.get('Email')} logged to {file_path}")
