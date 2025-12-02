from setuptools import setup, find_packages

setup(
    name="dsa-utils",
    version="0.1.0",
    description="Small DSA utilities project",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
)
