
from setuptools import setup, find_packages

setup(

    name="dqguardian",

    version="0.1.0",

    author="Niraj Karande",

    description=
    "Production-grade Data Quality & Drift Detection Framework",

    packages=find_packages(),

    install_requires=[

        "pandas",
        "numpy",
        "matplotlib",
        "scipy",
        "jinja2"

    ],

    python_requires=">=3.9"
)
