import sys
import os
from dotenv import load_dotenv

load_dotenv()

MAIN_PATH = os.getenv('MAIN_PATH')

sys.path.append(MAIN_PATH)


from TestData.file_label import Label
from Classifiers.departments import Department


class FileTag:

    def __init__(self):
        self.Label  = Label()


        DEPARTMENT = Department()

        roles = ['high', 'mid', 'low']


        self.Label.file_label(DEPARTMENT.SYSTEMS, roles)


        self.Label.commit_files()
        
        
        print(self.Label.get_frame())



