# Python Setup Instructions

## Why using virutal environments?
Using virtual environments in the context of the BabelBetes project is highly recommended when installing modules via `pip install -e ".[dev]"`. This ensures that all dependencies listed in `setup.py` are isolated to the BabelBetes project, preventing conflicts with other projects that might require different versions of the same modules. It also keeps your system-wide Python environment clean, and allows easy replication of the project’s environment on other systems, ensuring consistency across development setups.

## macOS
We recommend using both `pyenv` and `virtualenv` packages to manage virtual enviroments.
- **pyenv** manages multiple Python versions: This allows you to install and switch between different versions of Python system-wide.
- **virtualenv** creates isolated project environments: Each virtual environment has its own set of Python packages, isolating your project's dependencies and preventing conflicts with other projects or the system-wide Python installation.
- This allows switching between different versions of Python without affecting your current projects and working on projects that have different requirements (e.g., an older version of modules such as pandas).

1. Installing pyenv
- Install brew (if you don’t have it yet): [https://docs.brew.sh/Installation](https://docs.brew.sh/Installation)
- Install pyenv using brew:
  ```bash
  brew install pyenv
  ```

2. Installing Python
- List available versions using:
  ```bash
  pyenv versions
  ```
- Install a specific version using:
  ```bash
  pyenv install <version>  # e.g. pyenv install 3.9.6
  ```
- Note: You may need to install these dependencies before installing Python:
  ```bash
  brew install openssl readline sqlite3 xz zlib
  ```

3. Setting the global Python version
- Set a specific version as the global version using:
  ```bash
  pyenv global <version>  # e.g. pyenv global 3.9.6
  ```

4. Using pyenv with your shell (here, zsh)
- Add pyenv to your shell configuration:
  ```bash
  echo 'eval "$(pyenv init --path)"' >> ~/.zprofile
  echo 'eval "$(pyenv init -)"' >> ~/.zshrc
  ```

5. Installing the pyenv-virtualenv extension
- This extension allows you to create virtual environments using pyenv:
  ```bash
  brew install pyenv-virtualenv
  ```

6. Creating a virtual environment
- Create a virtual environment for a specific Python version and name:
  ```bash
  pyenv virtualenv <version> <name>  # e.g. pyenv virtualenv 3.9.6 my_env
  ```

7. Activating and deactivating a virtual environment (in shell)
- Activate a virtual environment:
  ```bash
  pyenv activate <environment name>  # e.g. pyenv activate my_env
  ```

8. Installing BabelBetes and its dependencies
- Make sure your virtual environment is activated (see step 7).
- From the root of the repository, install BabelBetes in editable mode with its development dependencies:
  ```bash
  pip install -e ".[dev]"
  ```
- To also run the notebooks, use `pip install -e ".[dev,notebook]"` instead.

## Windows

1. Ensure Python is installed: 
``` 
python --version
```
If needed, install Python and ensure “Add Python to PATH” is checked.

2. Navigate to your project directory: `cd C:\path\to\your\project`
3. Create a virtual environment named babelbetes`python -m venv babelbetes`
4. Activate the babelbetes virtual environment:
``` 
babelbetes\Scripts\activate
```
5. From the root of the repository, install BabelBetes in editable mode with its development dependencies:
``` 
pip install -e ".[dev]"
```
To also run the notebooks, use `pip install -e ".[dev,notebook]"` instead.

6. Deactivate the virtual environment: 
``` 
deactivate
```

That’s it! Now you’re working with the babelbetes virtual environment and can easily activate or switch to it when needed.
