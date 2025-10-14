from setuptools import setup

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name='trend-idea-gen',
    version='1.0.0',
    packages=['ideagen'],
    install_requires=[
        'requests>=2.25.0',
        'click>=8.0.0',
    ],
    entry_points={
        'console_scripts': [
            'trend-idea-gen = ideagen.main:main',
        ],
    },
    author='john kravin',
    author_email='johnkravin9@gmail.com',
    description='Generate coding project ideas from GitHub trends.',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/johnkravin9-design/trend-idea-gen',
    license='MIT',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.8',
)
