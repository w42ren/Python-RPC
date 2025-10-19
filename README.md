# python_rpc

Lightweight example Python package with a small CLI and tests. Scaffolded to be ready to push to GitHub.

Quickstart

1. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

3. Run tests:

```powershell
pytest -q
```

Push to GitHub

1. Create a new repository on GitHub (or use an existing one).
2. Initialize git, add remote, and push:

```powershell
git init
git add .
git commit -m "Initial scaffold"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

Replace <your-repo-url> with your GitHub repository URL.


Running the example server and client in VS Code
------------------------------------------------

This project includes a small XML-RPC server (`server.py`) and a client (`client.py`) that calls the server's `add` function.

Open the project in VS Code. You'll use two VS Code Run/Terminal panels (or the Run Python File button) — one for the server and one for the client.

1) Select the Python interpreter

- Press Ctrl+Shift+P -> "Python: Select Interpreter" and choose the interpreter from the `.venv` folder (if you created it). If you haven't created a venv yet, create one and then select it in VS Code.

2) Start the server (Run panel A)

- Open `server.py` in VS Code.
- Use the green Run button in the top-right of the editor ("Run Python File in Terminal") or right-click the editor and choose "Run Python File in Terminal". This will run the file using the selected interpreter.

Expected server output in the integrated terminal:

```
RPC server running on port 8000...
```

The server will continue running and listen on localhost:8000.

3) Run the client (Run panel B)

- Open `client.py` in another editor tab.
- Use the Run button or right-click -> "Run Python File in Terminal". The integrated terminal (or a new one) will execute the client using the same selected interpreter.

Expected client output in the terminal:

```
12
```

That output comes from calling `proxy.add(5, 7)` in `client.py` which returns 12.

Notes
- If you see an error about the Python interpreter or imports, ensure the `.venv` interpreter is selected and that `.venv` was created using `python -m venv .venv`.
- If VS Code doesn't show the green Run button, install the "Python" extension from Microsoft and reload the window.
- To stop the server, press the stop button in the terminal or close the terminal tab.
