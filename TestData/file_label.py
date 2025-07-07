from pathlib import Path
import os
from Classifiers.departments import Department
from ACL.file_acl import File
from file_tag.file_assign import Designation
from file_tag.classification import FileClassification


MAIN_PATH = os.getenv('MAIN_PATH')


class Label:
    
    def __init__(self):
        self.DEPARTMENT = Department()
        self.FILE_MANAGER = Designation()
        self.CLASSIFIER = FileClassification()


    def file_label(self, dept: str, roles: list):
        
        all_files = []
        
        for role in roles:
            
            current_role = role
            
            all_files.append(self.directories(dept, current_role))
        
        
        for i in range(len(all_files)):
            for j in range(len(all_files[i])):
                #Add all file objects to the main file list (prep for data frame)
                
                self.FILE_MANAGER.add_data_list(all_files[i][j])
        
        
        
        
    def directories(self, dept: str, role: str):
        
            temp_all_files = []
        
            directory = Path(f"{MAIN_PATH}/TestData/{dept}/{role}/")

            # List of all files
            files = [f.name for f in directory.iterdir() if f.is_file()]

            for file in files:
                
                file_path = f'{str(directory)}/{file}'
                
                temp_all_files.append(self.FILE_MANAGER.create_file(file_path, [role], dept))
                
            return temp_all_files
        
                
    def commit_files(self):
        
        self.CLASSIFIER.insert_df(self.FILE_MANAGER.file_list)
        
        
    def get_frame(self):
        
        return self.CLASSIFIER.classification_frame