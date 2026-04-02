# ⚛️ MEW2: Semi-Automated MQ-NMR Experiment Analysis

<div align="center">

![MEW2 Logo](Mew2_solo.png) <!-- Using detected logo -->

[![GitHub stars](https://img.shields.io/github/stars/fmsalamanca/mew2?style=for-the-badge)](https://github.com/fmsalamanca/mew2/stargazers)

[![GitHub forks](https://img.shields.io/github/forks/fmsalamanca/mew2?style=for-the-badge)](https://github.com/fmsalamanca/mew2/network)

[![GitHub issues](https://img.shields.io/github/issues/fmsalamanca/mew2?style=for-the-badge)](https://github.com/fmsalamanca/mew2/issues)

[![GitHub license](https://img.shields.io/github/license/fmsalamanca/mew2?style=for-the-badge)](LICENSE) <!-- TODO: Add a LICENSE file -->

**A powerful Python-based desktop application for streamlined Multi-Quantum Nuclear Magnetic Resonance (MQ-NMR) data analysis.**

</div>

## 📖 Overview

MEW2 is a specialized scientific tool designed to semi-automate the complex analysis of Multi-Quantum Nuclear Magnetic Resonance (MQ-NMR) experiments. Built primarily with Python, it aims to simplify data processing and interpretation for researchers and scientists working in the field of NMR spectroscopy. The project offers both a standalone executable for ease of use on Windows and a Python script for those who prefer a more flexible, script-based workflow within their research environment.

## ✨ Features

-   **Semi-Automated MQ-NMR Data Analysis**: Reduces manual effort in processing experimental data.
-   **Core NMR Processing**: Includes dedicated functionalities for handling various aspects of NMR data.
-   **Advanced Numerical Methods**: Integrates external tools like `ftikreg` for sophisticated data inversion and regularization techniques.
-   **Executable Distribution**: Provides a ready-to-use Windows executable (`MEW2.exe`) for quick deployment.
-   **Script-Based Flexibility**: Offers the underlying Python script (`MEW2.py`) for custom modifications and integration into larger research pipelines.
-   **Configurable Parameters**: Allows customization of analysis parameters through dedicated configuration files.


## 🛠️ Tech Stack

**Core Language:**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

**Scientific Computing (Inferred):**

![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

![SciPy](https://img.shields.io/badge/SciPy-8F8F8F?style=for-the-badge&logo=scipy&logoColor=white)
<!-- Matplotlib often used for plotting in scientific Python tools -->

![Matplotlib](https://img.shields.io/badge/Matplotlib-003C6F?style=for-the-badge&logo=matplotlib&logoColor=white)

**Application Packaging:**
<!-- Inferred from .exe distribution -->

![PyInstaller](https://img.shields.io/badge/PyInstaller-000000?style=for-the-badge&logo=pyinstaller&logoColor=white)

## 🚀 Quick Start

MEW2 can be used either as a pre-compiled Windows executable or by running the Python script directly.

### Prerequisites

**For running the Python script:**
-   **Python**: Version 3.x (recommended)
-   **Required Python Libraries**:
    -   `numpy`
    -   `scipy`
    -   `matplotlib` (likely for data visualization)

### Installation

#### Option 1: For End-Users (Windows Executable)

1.  **Download the executable**
    You can download the compiled Windows executable `MEW2.exe` directly from the repository.
    Alternatively, a compressed archive `MEW2.rar` containing the executable might be available.
    [Download `MEW2.exe`](https://github.com/fmsalamanca/mew2/raw/main/MEW2.exe)
    [Download `MEW2.rar`](https://github.com/fmsalamanca/mew2/raw/main/MEW2.rar)

2.  **Run the application**
    Simply double-click `MEW2.exe` to launch the application.

#### Option 2: For Developers/Researchers (Python Script)

1.  **Clone the repository**
    ```bash
    git clone https://github.com/fmsalamanca/mew2.git
    cd mew2
    ```

2.  **Install Python dependencies**
    It is highly recommended to use a virtual environment.
    ```bash
    # Create a virtual environment
    python -m venv venv
    # Activate the virtual environment
    # On Windows:
    .\venv\Scripts\activate
    # On macOS/Linux:
    source venv/bin/activate

    # Install the necessary libraries (inferred)
    pip install numpy scipy matplotlib
    ```
    <!-- TODO: If a requirements.txt file existed, replace with `pip install -r requirements.txt` -->

### Usage

#### Running the Executable

1.  Navigate to the directory where you downloaded `MEW2.exe`.
2.  Double-click `MEW2.exe`.
3.  Follow the on-screen instructions for loading MQ-NMR data and performing analysis.

#### Running the Python Script

1.  Ensure you have followed the installation steps for the Python script and activated your virtual environment.
2.  Execute the main script:
    ```bash
    python MEW2.py
    ```
3.  The application will start, and you can proceed with your analysis.

#### Configuration Files

The `ftikreg.dat` and `ftikreg.par` files are used by the `ftikreg` component for data input and parameter configuration, respectively. You may need to edit `ftikreg.par` to adjust specific parameters for your analysis.

## 📁 Project Structure

```
mew2/
├── MEW2.exe            # Windows executable for the application
├── MEW2.py             # Main Python script for MQ-NMR analysis
├── MEW2.rar            # Compressed archive of the application
├── Mew2_W.ico          # Application icon (white variant)
├── Mew2_solo.ico       # Application icon (solo variant)
├── Mew2_solo.png       # Application logo/splash image
├── NMR.py              # Python module containing NMR-specific functions and utilities
├── ftikreg.dat         # Data input file for the ftikreg numerical component
├── ftikreg.par         # Parameter configuration file for the ftikreg component
└── ftikreg_2.00.exe    # Auxiliary executable for specialized numerical regularization
```

## ⚙️ Configuration

### Parameter Files

-   **`ftikreg.par`**: This file contains parameters that control the behavior of the `ftikreg` component. Researchers should review and modify this file according to their experimental data and analysis requirements. The exact format and configurable options are defined within the `ftikreg` tool.

### Data Files

-   **`ftikreg.dat`**: This file is an input data file for the `ftikreg` component. Its structure will depend on the expected input format for the numerical regularization process.

## 🔧 Development

For developers interested in extending or modifying MEW2, a basic Python development setup is required.

### Development Setup

1.  Follow the "Installation - Option 2: For Developers/Researchers" steps.
2.  Open `MEW2.py` and `NMR.py` in your preferred Python IDE (e.g., VS Code, PyCharm) to explore the codebase.

### Building the Executable (Optional)

If you modify the Python source and wish to re-package it into an executable, you would typically use a tool like PyInstaller.
```bash

# This is an example command assuming PyInstaller is installed

# The exact command might vary based on your specific setup and requirements

# PyInstaller must be installed: pip install pyinstaller

# pyinstaller MEW2.py --onefile --windowed --icon=Mew2_solo.ico
```
<!-- TODO: Add actual build command if PyInstaller spec file is present or can be accurately inferred -->

## 🤝 Contributing

We welcome contributions to MEW2! If you have suggestions for improvements, bug fixes, or new features, please open an issue or submit a pull request.

Please ensure your code adheres to a consistent style and includes appropriate documentation.

## 📄 License

This project is currently without an explicit license. Please contact the repository owner for licensing details.
<!-- TODO: Add a LICENSE file (e.g., MIT, Apache 2.0, GPLv3) to the repository. -->

## 🙏 Acknowledgments

-   **Python Community**: For the robust language and ecosystem.
-   **NumPy & SciPy**: Fundamental libraries for scientific computing in Python.
-   **ftikreg**: The underlying numerical regularization tool used within this project.

## 📞 Support & Contact


-   🐛 **Issues**: Report bugs or suggest features via [GitHub Issues](https://github.com/fmsalamanca/mew2/issues)

---

<div align="center">

**⭐ Star this repo if you find it helpful!**

Made with ❤️ by [fmsalamanca](https://github.com/fmsalamanca)

</div>
