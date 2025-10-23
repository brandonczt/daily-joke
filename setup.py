from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="daily-joke",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="每天获取一个笑话的小工具",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourname/daily-joke",
    packages=find_packages(),
    include_package_data=True,
    install_requires=["requests"],
    entry_points={
        "console_scripts": [
            "daily-joke=daily_joke.cli:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.7',
)