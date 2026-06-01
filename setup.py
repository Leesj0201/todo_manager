from setuptools import setup, find_packages

setup(
    name="todo_manager",
    version="1.0.0",
    author="홍길동",
    author_email="honggildong@example.com",
    description="우선순위·기한·태그로 할 일을 관리하는 Python 패키지",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[],
)
