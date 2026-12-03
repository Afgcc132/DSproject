import setuptools

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

__version__ = "0.0.1"

SRC_REPO = "DSproject"

setuptools.setup(
    name=SRC_REPO,
    version=__version__,
    description="End-to-end Data Science project",
    long_description=long_description,
    long_description_content_type="text/markdown",
    package_dir={"": "src"},
    packages=setuptools.find_packages(where="src"),
)
