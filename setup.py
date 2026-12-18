# helps to create our ml model as a package and then any one can install this package and any one can use it
from setuptools import find_packages , setup
from typing import List

HYPEN_E_DOT='-e .'

def get_requirements(file_path:str)->List[str]:
    '''
    this funtion will return the list of the requirements
    '''

    requirements=[]
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements = [
            req.replace("\n", "").split("#")[0].strip()
            for req in requirements
        ]
        
        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)

        return requirements

setup(
    name='mlproject',
    version='0.0.1',
    author='Kunal',
    author_email='krahangdale680@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)