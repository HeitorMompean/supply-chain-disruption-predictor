from setuptools import setup, find_packages

setup(
    name="supply-chain-disruption-predictor",
    version="1.0.0",
    description="AI-powered system to predict supply chain disruptions",
    author="Heitor's Property",
    author_email="contact@heitorproperty.com",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "aiohttp==3.9.4",
        "fastapi==0.109.2",
        "uvicorn==0.27.1",
        "python-dotenv==1.0.1",
        "numpy==1.24.3",
        "pandas==2.0.3",
        "requests==2.31.0",
        "asyncio-mqtt==0.11.1",
        "pydantic==2.6.1",
        "streamlit>=1.29.0"
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "black",
            "flake8",
        ]
    },
    entry_points={
        "console_scripts": [
            "supplychain-ai=src.app:main",
            "supplychain-api=src.api:main",
        ],
    },
    python_requires=">=3.8",
)