
from ACL.file_acl import File

from Classifiers.departments import Department

import pandas as pd

class FileClassification:
    
    def __init__(self):
        """
        Manager class for inserting files into a classification form (Pandas DataFrame), Data frame holds the following parameters:
            - [Departments]: Cols that hold dictionaries
            - [Each Cell]: Holds a dictionary object {'Path': os.path, 'Roles': list[Roles]}
        """
        
        
        self.DEPARTMENT = Department()

    
        self.classification_frame = pd.DataFrame(
            {
                f'{self.DEPARTMENT.PRODUCT_ENGINEERING}': [],
                f'{self.DEPARTMENT.IT}': [],
                f'{self.DEPARTMENT.DIY}': [],
                f'{self.DEPARTMENT.FINANCE}': [],
                f'{self.DEPARTMENT.HR}': [],
                f'{self.DEPARTMENT.SYSTEMS}': [],
                f'{self.DEPARTMENT.MARKETING}': [],
            }
        )
        
        print(type(self.classification_frame))
        
        
    def insert_df(self, data: list[File]):
        """
        Insert each File as a row, placing its dict in the correct department column.
        Other department columns will be NaN.
        """
        for file in data:
            try:
                dept = file.department
                file_dict = file.to_dict()

                # create a row with all columns = NaN, except current department
                row = {col: None for col in self.classification_frame.columns}
                row[dept] = file_dict

                # Append the new row
                self._classification_frame = pd.concat(
                    [self._classification_frame, pd.DataFrame([row])],
                    ignore_index=True
                )

            except Exception as e:
                
                #If THIS DOESNT WORK IDK ANYMORE!
                print(f'[insert_df]: {e}')
                    
                
    @property
    def classification_frame(self) -> pd.DataFrame:
        """
        Safe Call of DataFrame Refrence
        """
        return self._classification_frame
    
    
    @classification_frame.setter
    def classification_frame(self, new_frame):
        self._classification_frame = new_frame