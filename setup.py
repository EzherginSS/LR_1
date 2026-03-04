from setuptools import setup, find_packages

setup(
    name="cdap-retail",
    version="0.1.0",
    description="Corporate Data Analytics Platform — прогнозирование спроса на сезонные товары",
    author="EzherginSS",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "pandas",
        "requests",
    ],
    entry_points={
        "console_scripts": [
            "cdap-load=src.loader:download_data",
        ],
    },
)
