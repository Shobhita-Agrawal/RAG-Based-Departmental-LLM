
class User:
    def __init__(self, name: str, departmentrtment: str, roles: list): 
        self.name = name
        self.department = departmentrtment
        self.roles = roles
        self.files = list()



#Getters
    @property
    def department(self) -> str:
        """
        Safe call of the department that this user belongs to
        """

        return self._department

    @property
    def roles(self) -> list:
        """
        Safe call of the roles that this user belongs to
        """

        return self._roles
    
    @property
    def name(self) -> str:
        """
        Safe call of the name that this user belongs to
        """
        return self._name
    
    @property
    def files(self) -> list:
        """
        Safe call of the files that this user belongs to
        """
        return self._files



#Setters

    @department.setter
    def department(self, new_department):
        """
        Safe set/override of the department that this user belongs to
        """
        self._department = new_department

    @roles.setter
    def roles(self, new_roles):
        """
        Safe set/override of the roles that this user belongs to
        """
        self._roles = new_roles

    @name.setter
    def name(self, new_name):
        """
        Safe set/override of the name that this user belongs to
        """
        self._name = new_name

    @files.setter
    def files(self, new_files):
        """
        Safe set/override of the file paths that this user belongs to
        """
        self._files = new_files

    

    