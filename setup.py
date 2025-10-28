# from setuptools import setup, find_packages
# from typing import List



# HYPEN_E_DOT = "-e ."

# # def get_requirements(file_path:str)->list[str]:
# #     '''this function will return thelist of requirements'''
    
# #     with open(file_path) as file_obj:
# #         requirements = file_obj.readlines()
# #         requirements = [req.replace("\n","") for req in requirements]
# #         if HYPEN_E_DOT in requirements:
# #             requirements.remove(HYPEN_E_DOT)
                    
# #     return requirements





# def get_requirements(file_path: str) -> List[str]:
#     """Return list of requirements"""
#     with open(file_path) as file_obj:
#         requirements = file_obj.readlines()
#         requirements = [req.strip() for req in requirements if req.strip()]  # remove \n and empty lines
        
#         # remove editable install if present
#         requirements = [req for req in requirements if req != "-e ."]
    
#     return requirements

# setup(
#     name="mlproject",
#     version='0.0.1',
#     author='Krish',
#     author_email='aditikapse17@gmail.com',
#     packages=find_packages(),
#     install_requires= get_requirements('requirements.txt')


# )



from setuptools import find_packages, setup
from typing import List

HYPEN_E_DOT='-e .'

def get_requirements(file_path:str) -> list[str]:
    '''this function will return the list of requirements'''
    requirements=[]
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n","") for req in requirements]
        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)

        

setup(
    name="mlproject",
    version="0.0.1",
    author="Krish",
    author_email=" aditikapse17@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
        
    
)