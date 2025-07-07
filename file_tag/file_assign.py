import os
from dotenv import load_dotenv
import sys

load_dotenv()

MAIN_PATH = os.getenv('MAIN_PATH')

sys.path.append(MAIN_PATH)


from ACL.file_acl import File
from Classifiers.departments import Department


class Designation:
    
    def __init__(self):
        self.DEPARTMENTS = Department()
        
        self.file_list = list()
    
    
    
    def create_file(self, path, role, dept):
  
        """
        Returns an instance of a file object with given path and roles
            - path: str of system (local path of file)
            - role: list of roles given to the file
        """      
  
        curr_file = File(path, role, dept)
        
        
        
        return curr_file
    
    
    
    
    
    def add_data_list(self, file: File):
        self.file_list.append(file)
        
        
        
        
        
    @property
    def file_list(self):
        return self._file_list
    
    
    @file_list.setter
    def file_list(self, new_list: list):
        
        self._file_list = new_list
    
    
    
