from setuptools import setup, find_packages
from prcli import __version__

setup(
    name="prcli",
    version=__version__,
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "click>=8.0.0",
        "arxiv>=1.4.0",
        "pyyaml>=6.0",
        "pypdf>=6.0.0",
        "pdfplumber>=0.11.0",
        "markdown>=3.0.0",
        "beautifulsoup4>=4.0.0",
        "lxml>=5.0.0",
        "pillow>=10.0.0",
        "deep-translator>=1.11.0",
    ],
    entry_points={
        "console_scripts": [
            "prcli = prcli.cli:main",
        ],
    },
    author="Ashley / researchSkills contributors",
    description="Paper CLI - Academic paper search, reading, and writing toolkit",
    long_description=open("README.md", encoding="utf-8").read() if open("README.md", encoding="utf-8") else "",
    long_description_content_type="text/markdown",
    url="https://github.com/ashleyxly/researchSkills/tree/main/academic-research-toolkit/prcli",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
)
