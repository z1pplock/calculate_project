from setuptools import setup, find_packages

setup(
    name="pro-calculator",
    version="1.0.0",
    description="Professional Calculator with multi-language support",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "setuptools>=65.0.0",
    ],
    extras_require={
        "graphs": ["matplotlib>=3.7.0", "numpy>=1.24.0"]
    },
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "procalc=main:main",
        ],
    },
)