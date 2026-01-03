# 🐼 Complete Pandas Tutorial

A comprehensive, hands-on tutorial for learning Pandas - the powerful Python data manipulation library.

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Pandas Version](https://img.shields.io/badge/pandas-2.0%2B-green.svg)](https://pandas.pydata.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📚 Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Tutorial Modules](#tutorial-modules)
- [Getting Started](#getting-started)
- [Sample Data](#sample-data)
- [Contributing](#contributing)
- [Resources](#resources)

## 🎯 Overview

This tutorial provides a complete learning path for Pandas, from basics to advanced topics including:
- Data structures (Series, DataFrame)
- Data manipulation and cleaning
- File I/O operations (CSV, Excel, JSON, SQL, Parquet, etc.)
- Data visualization
- Performance optimization
- Parallel and distributed processing

**🎉 ALL 12 NOTEBOOKS ARE COMPLETE** with working code examples, explanations, and practice exercises!

Perfect for beginners and intermediate users looking to master Pandas!

## 💻 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Install Pandas

```bash
# Install Pandas
pip install pandas

# Install additional dependencies for tutorials
pip install pandas numpy matplotlib seaborn openpyxl xlrd sqlalchemy pyarrow fastparquet
```

### Install Jupyter Notebook (Required for tutorials)

```bash
pip install jupyter notebook
```

### Optional: Install for parallel processing

```bash
pip install dask modin ray
```

## 📁 Project Structure

```
pandas-tutorial-complete/
│
├── README.md                          # This file
├── requirements.txt                   # Python dependencies
├── .gitignore                        # Git ignore file
│
├── notebooks/                        # Tutorial notebooks
│   ├── 01_installation_setup.ipynb
│   ├── 02_pandas_basics.ipynb
│   ├── 03_data_structures.ipynb
│   ├── 04_data_selection_indexing.ipynb
│   ├── 05_data_cleaning.ipynb
│   ├── 06_data_transformation.ipynb
│   ├── 07_groupby_aggregation.ipynb
│   ├── 08_merging_joining.ipynb
│   ├── 09_file_io_operations.ipynb
│   ├── 10_visualization.ipynb
│   ├── 11_time_series.ipynb
│   └── 12_parallel_distributed.ipynb        # ALL NOTEBOOKS COMPLETE ✅
│
├── sample_data/                      # Sample datasets
│   ├── sales_data.csv
│   ├── employees.xlsx
│   ├── products.json
│   ├── customers.parquet
│   └── database.db
│
└── images/                          # Tutorial images and plots
```

## 📖 Tutorial Modules

### ✅ Module 1: Installation & Setup (COMPLETE)
- Installing Pandas with pip
- Environment setup and configuration
- Importing libraries and version checking
- Dependency verification
- Quick start examples

### ✅ Module 2: Pandas Basics (COMPLETE)
- Series and DataFrame creation (multiple methods)
- Viewing and inspecting data
- Basic operations and statistics
- Column selection and manipulation
- Sorting and value counts

### ✅ Module 3: Data Structures (COMPLETE)
- Series in depth (creation, indexing, operations)
- DataFrame in depth (attributes, methods)
- Index objects (types, MultiIndex)
- Data types and conversion
- Memory optimization techniques

### ✅ Module 4: Data Selection & Indexing (COMPLETE)
- loc and iloc for selection
- Boolean indexing with conditions
- Query method for filtering
- isin() and string methods
- Advanced indexing techniques

### ✅ Module 5: Data Cleaning (COMPLETE)
- Detecting and handling missing data
- Removing duplicates
- String operations and transformations
- Data type conversion
- Outlier detection

### ✅ Module 6: Data Transformation (COMPLETE)
- apply() and map() functions
- Sorting and ranking
- Pivot tables and melt
- Binning and discretization
- DateTime extraction

### ✅ Module 7: GroupBy & Aggregation (COMPLETE)
- GroupBy operations (single and multiple)
- Aggregation functions and statistics
- Transform and filter
- Pivot tables and crosstab
- Time-based grouping

### ✅ Module 8: Merging & Joining (COMPLETE)
- Concatenation (vertical and horizontal)
- Merge operations (inner, left, right, outer)
- Join method for index-based joining
- Merging on multiple columns
- Practical data enrichment

### ✅ Module 9: File I/O Operations (COMPLETE)
- CSV, Excel, JSON files
- SQL databases (SQLite, SQLAlchemy)
- Parquet and HDF5 formats
- HTML tables and clipboard
- Performance comparison

### ✅ Module 10: Visualization (COMPLETE)
- 10+ plot types (line, bar, scatter, etc.)
- Integration with Matplotlib
- Integration with Seaborn
- Subplots and customization
- Saving plots in multiple formats

### ✅ Module 11: Time Series (COMPLETE)
- DateTime creation and parsing
- Time-based indexing and selection
- Resampling and rolling windows
- Shifting and lagging
- Time zone handling

### ✅ Module 12: Parallel & Distributed Processing (COMPLETE)
- Vectorization (100x speedup)
- Memory optimization (70% reduction)
- Dask for parallel computing
- Modin for distributed DataFrames
- Performance best practices

## 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd pandas-tutorial-complete
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```

4. **Start with Module 1:**
   Navigate to `notebooks/01_installation_setup.ipynb` and begin your learning journey!

## 📊 Sample Data

The `sample_data/` directory contains various datasets used throughout the tutorials:

- **sales_data.csv**: Sales transactions data
- **employees.xlsx**: Employee information
- **products.json**: Product catalog
- **customers.parquet**: Customer demographics
- **database.db**: SQLite database with multiple tables

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📚 Resources

### Official Documentation
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Pandas Getting Started](https://pandas.pydata.org/getting_started.html)
- [Pandas User Guide](https://pandas.pydata.org/docs/user_guide/index.html)

### Additional Learning
- [10 Minutes to Pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [Pandas Cheat Sheet](https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf)
- [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⭐ Show Your Support

If you find this tutorial helpful, please consider giving it a star!

---

**Happy Learning! 🎉**
