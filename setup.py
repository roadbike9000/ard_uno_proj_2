"""
Setup configuration for ard_uno_proj_2
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

setup(
    name="ard_uno_proj_2",
    version="0.1.0",
    author="Jeff Smathers using Claude ",
    author_email="roadbike.rjs@gmail.com",
    description="Project 2 Spaceship Interface",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Jeff Smathers using Claude /ard_uno_proj_2",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.9",
    install_requires=[
        # Runtime dependencies go here
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "pylint>=2.15.0",
            "mypy>=0.990",
            "isort>=5.10.0",
        ],
    },
)
