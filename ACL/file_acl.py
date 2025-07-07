import os 
from pathlib import Path

class File:
    def __init__(self, path: str, roles=None, department: str = ""):
        """
        Creates an instance of a file, allowing for the file to be tracked through its path and have roles assigned to it

            - path: a string used for creating a path object that tracks the current file
            - roles: a list given to the file controlling who can access it
            - department: a string that determines what department this file belongs to
        """
        
        self._path = Path(path)
        self._roles = roles if roles is not None else []
        self._department = department

        
    
    @property
    def department(self):
        """
        Safe call of the department that this file belongs
        """

        return self._department

    @property
    def path(self):
        """
        Safe call of returning file paths (that they have access too)
        """
        return self._path

    @property
    def roles(self):
        """
        Safe call of returning file roles
        """
        return self._roles



    #if ever needed, override existing values for files
    @department.setter
    def department(self, new_department):
        self._department = new_department

    @path.setter
    def path(self, new_path):
        self._path = new_path

    @roles.setter
    def roles(self, new_roles: list):
        self._roles = new_roles



    def canAccess(self, input_role) -> list:
        """
        Given an array of input roles, returns a list of roles the user instance has access to.
            - role: list object of roles that need to be checked against user

        Returns: List of roles that matched the user's case
        """

        #temporary list that will hold the roles that match with the user
        match_roles = list()


        user_role = self.roles

        for i in range( len(input_role) ):
            for j in range( len(user_role) ):
                

                if input_role[i] == user_role[j]:
                    match_roles.append(input_role[i])

        return match_roles



    def to_dict(self):
        """
        Turn file instance into dict, useful for when inserting files into dataframe
        """
        
        return {'file': self.path, 'roles': self.roles}
    
