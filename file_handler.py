import pandas as pd
import os


class FileHandler:

    def __init__(self, file_name="expenses.csv"):
        self.file_name = file_name

    # Create CSV File if it doesn't exist
    def create_file(self):
        if not os.path.exists(self.file_name):
            df = pd.DataFrame(
                columns=["Category", "Amount", "Date"]
            )
            df.to_csv(self.file_name, index=False)

    # Read Data from CSV
    def read_data(self):
        self.create_file()
        return pd.read_csv(self.file_name)

    # Save Data to CSV
    def save_data(self, dataframe):
        dataframe.to_csv(self.file_name, index=False)