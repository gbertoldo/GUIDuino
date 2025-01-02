import os
"""
cmd='pyinstaller'
  +' --clean' # Removes previous compilation
  +' --onedir' # Puts the executable and libs in one directory
  #+' --onefile' # Puts the executable and libs in a single file
  +' --windowed' # Windowed application
  +' --icon="./fig/guiduino.ico"' # Adds the application icon
  +' --add-data "./fig/*.png;fig/"' # Adds the figures to the executable
  +' --name guiduino' # Names the executable
  +' main.py' # Start file
"""
cmd='pyinstaller --clean --onefile --windowed --icon="./fig/guiduino.ico" --add-data "./fig/*.png;fig/" --name guiduino main.py'
#cmd='pyinstaller --clean --onedir --windowed --icon="./fig/guiduino.ico" --add-data "./fig/*.png:fig/" --name guiduino main.py'



os.system(cmd)
