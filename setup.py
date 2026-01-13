from setuptools import setup, find_packages

setup(
    name="question-answering-system",
    version="1.0.0",
    description="A Question Answering System using BERT and Transformers",
    author="AI/ML Student",
    packages=find_packages(),
    install_requires=[
        "transformers>=4.30.0",
        "torch>=2.0.0",
        "numpy>=1.24.0",
        "pandas>=2.0.0",
        "sentencepiece>=0.1.97",
        "protobuf>=3.20.0",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "qa-system=main:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
