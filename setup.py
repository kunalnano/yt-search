import sys
from setuptools import setup, find_packages

def get_py2app_options():
    """Get py2app options if on macOS."""
    if sys.platform == 'darwin':
        return {
            'py2app': {
                'app': ['ym_search/ym_search_gui.py'],
                'argv_emulation': True,
                'packages': ['ym_search'],
            }
        }
    return {}

def get_setup_requires():
    """Get setup_requires if on macOS."""
    if sys.platform == 'darwin':
        return ['py2app']
    return []

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ym-search-terminal",
    version="1.0.0",
    author="Al Sharma",
    author_email="",
    description="Algorithm-free YouTube Music search in your terminal",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/kunalnano/ym-search",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
        "Environment :: Console",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "ym-search=ym_search.main:main",
            "yms=ym_search.main:main",
        ],
    },
    keywords="youtube music search terminal cli algorithm-free",
    project_urls={
        "Bug Reports": "https://github.com/kunalnano/ym-search/issues",
        "Source": "https://github.com/kunalnano/ym-search",
    },
    options=get_py2app_options(),
    setup_requires=get_setup_requires(),
)
