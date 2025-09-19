import os
import tkinter as tk
import pandas as pd
from tkinter import filedialog
from IPython.display import clear_output

# Open Tk window, ask for user file, and close Tk window. Returns directory.
def ask_directory(initial_path,message=None):
    root_window = tk.Tk()
    folder_directory = filedialog.askdirectory(initialdir = initial_path,
                                               title = message)

    root_window.destroy()
    
    return(folder_directory)


# Acesses dataframe. Returns storage directory if previously given; prompts and stores directory if not.
def get_storage_directory(user_dir):

    # Load in Management CSV.
    csv_path = './Pipeline_Management.csv'
    df = pd.read_csv(csv_path)

    # If already set up, get previously-established directory.
    if user_dir in list(df['directory']):
        data_storage_directory = df.loc[list(df['directory']).index(user_dir),'data_storage_directory']

    # If not set up, ask and store directory.
    else:

        # Get input for filepath
        data_storage_directory = ask_directory(r'R:\data_analysis','Where would you like this data stored?')

        # Update dataframe
        curr_ind = len(df.index)
        df.loc[curr_ind,'directory'] = user_dir
        df.loc[curr_ind,'data_storage_directory'] = data_storage_directory

        # Save CSV
        df.to_csv(csv_path,index=False)

    # Return path to data storage
    return(data_storage_directory)