from setuptools import setup, find_packages
from typing import List

HYPHEN_E_DOT = '-e .'

def read_requirements(file_path: str) -> List[str]:
    """Read the requirements from a file and return them as a list."""
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace ('\n', ' ') for req in requirements]
        
        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)
        
    return requirements

setup(
    name='mlproject',
    version='0.1.0',
    author='Ch Gyaneswar Rao',
    author_email="chgyaneswar1971@gmail.com",
    packages=find_packages(),
    install_requires=read_requirements('requirements.txt')
)