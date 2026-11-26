# Scripting-Project
Year2 Scripting Project - File Triage

Author: Emilis Kasparavicius, A00026439

Before running the program, you may need to change the directory path inside the main() function in Project.py to match the location where you downloaded or saved the project on your computer.

Inside the main() function, locate the line:
project_folder = Path("C:/Users/emili/Documents/Year2ScriptingProject/COMP_H2702_File_Triage_Student_Package")

Replace the path inside the quotation marks with the full path to your own project package folder. The folder you point to should contain the hashes_reference.csv file.
For example, if the project is saved on your Desktop, the path may look like:
project_folder = Path("C:/Users/YourUsername/Desktop/COMP_H2702_File_Triage_Student_Package")

Replace YourUsername with your own Windows username and adjust the path if you saved the folder somewhere else.

How to find your folder path on Windows:
Open the folder containing your project files in File Explorer.
Click the address bar at the top of File Explorer.
Copy the folder's full path.
Replace the existing path inside the Path("...") statement in the main() function with your copied path.
Save the Python file.

Make sure the path points to the main project package folder containing hashes_reference.csv, rather than just the Python script or an individual sample file.

  How to Run the Program
Step 1: Download the project
Download or clone the project files from the GitHub repository and place them in a folder on your computer.
Make sure the Python script and hashes_reference.csv file are available in the project folder.

Step 2: Open the project
Open the project folder in an IDE such as Visual Studio Code or use a terminal to navigate to the folder containing the Python script.

Run the Project.py for the main program, information will be saved to reports. 
The Tests.py can be executed to see the individual outputs in the terminal, you will have to change the path from the project folder variable to where the folder is saved in order for it to run properly.

When the program starts from the Project.py, it asks:
Folder to scan (press Enter for samples):
Press Enter without entering a path to use the predefined project folder.
Or you can test any path to a folder you want to scan.
