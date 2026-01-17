from setuptools import setup, find_packages

setup(
    name="sxwnl",
    version="0.1.0",
    author="BlueLotus777",
    description="寿星万年历 Python 版 - 高精度天文历法计算库",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/BlueLotus777/sxwnl",
    packages=find_packages(),
    # 必须包含 JSON 数据文件
    package_data={
        "sxwnl": ["*.json", "*.pkl"],
    },
    include_package_data=True,
    install_requires=[], # 纯 Python 无需外部依赖
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
)