"""
Setup configuration for the test project
"""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="flask-task-api",
    version="1.0.0",
    author="Test Author",
    description="A simple Flask Task API for testing",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Anthology-92304/test",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "Flask==3.0.0",
    ],
    extras_require={
        "dev": [
            "pytest==7.4.3",
            "pytest-cov==4.1.0",
            "python-dotenv==1.0.0",
        ]
    }
)
