# To-Do List App with Python

A simple, interactive command-line To-Do List application built with Python. This app allows users to manage personal tasks with authentication, persistent storage, and essential task management features.

## Features
- **User Authentication:** Register and login with a username and password (stored securely in `users.json`).
- **Task Management:**
  - Add tasks with title and description
  - View all tasks
  - Mark tasks as complete
  - Delete tasks
- **Persistent Storage:** All users and tasks are saved in JSON files (`users.json`, `tasks.json`).
- **Unique Task IDs:** Each task is assigned a unique identifier for easy management.

## Getting Started

### Prerequisites
- Python 3.7+

### Installation
1. Clone the repository:
   ```powershell
   git clone https://github.com/MYounus-Codes/to-do-list-app-with-python.git
   cd to-do-list-app-with-python
   ```
2. (Optional) Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. Install dependencies (if any):
   ```powershell
   pip install -r requirements.txt
   ```

### Usage
Run the app from the command line:
```powershell
python main.py
```
Follow the prompts to register, login, and manage your tasks.

## File Structure
- `main.py` — Main application logic
- `users.json` — Stores user credentials
- `tasks.json` — Stores user tasks
- `README.md` — Project documentation
- `pyproject.toml`, `uv.lock` — (Optional) Dependency management

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request.

## License
This project is licensed under the MIT License.

## Author
- [MYounus-Codes](https://github.com/MYounus-Codes)

---
Feel free to customize this README for your needs.
