from setuptools import setup, find_packages

setup(
    name="sxwnl-python",
    version="0.1.0",
    packages=find_packages(),
    # 必须包含 JSON 数据文件
    package_data={
        "sxwnl": ["*.json", "*.pkl"],
    },
    include_package_data=True,
    install_requires=[], # 纯 Python 无需外部依赖
)