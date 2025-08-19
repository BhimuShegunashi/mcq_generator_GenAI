from setuptools import find_packages,setup

setup(
    name='mcq_generator_GenAI',
    version='0.0.1',
    author='Bhima Shegunashi',
    author_email='bhimushegunashi@gmail.com',
    install_requires=["openai","langchain","streamlit","python-dotenv","PyPDF2"],
    packages=find_packages()
)