from setuptools import setup, find_packages

setup(
    name="hash-verify",
    version="1.0.0",
    author="Your Name",
    description="A smart universal terminal checksum calculator",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "hash-verify=hash_verify_pkg.main:check_file_hash",
        ],
    },
)
