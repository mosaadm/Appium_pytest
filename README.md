
# appium-pytest

Opinionated Appium + pytest project scaffold demonstrating best practices for small teams.

What this repo provides
- Lightweight pytest plugin that exposes `--appium-server` and a session-scoped `driver` fixture.
- Clean `tests/conftest.py` that only registers plugins; Appium logic lives in `src/appium`.
- Small example component under `src/component` 
- A `--repeat` plugin that integrates with `pytest-repeat` for repeating tests.

Preferred setup (Poetry)

This project uses Poetry for dependency and virtualenv management. The repository includes `pyproject.toml`.

Install dependencies and create an in-project virtualenv:

```bash
# if you want the venv inside the repo
poetry config virtualenvs.in-project true
poetry install
```

Run tests inside the Poetry-managed venv:

```bash
poetry run pytest 
```

Run Appium tests (requires a running Appium server):

```bash
export APPIUM_SERVER_URL=http://localhost:4723/wd/hub
poetry run pytest -q -m appium
```

Use .env files (.env.local preferred)
------------------------------------

You can store environment variables in a `.env` file in the project root instead of exporting them in the shell. The pytest Appium plugin will automatically load environment variables from the first existing file it finds in this order:

1. `.env.local` (preferred for local, non-committed overrides)
2. `.env`
3. `.env.test`

Example `.env.local` (don't commit secrets):

```
APPIUM_SERVER_URL=http://localhost:4723/wd/hub
PLATFORM_NAME=Android
DEVICE_NAME=Android Emulator
```

Then run the Appium tests (no need to export the vars):

```bash
poetry run pytest -q -m appium
```

Repeat tests
- This repo provides a `--repeat` CLI option (via `src.pytest_plugins.pytest_repeat`). It maps to the community `pytest-repeat` plugin when installed.
- Example: run each test 3 times:

```bash
poetry run pytest -q --repeat 3
```

If `pytest-repeat` is not installed you'll see a warning explaining how to add it (`poetry add -D pytest-repeat`). The project already includes `pytest-repeat` as a dev dependency in `pyproject.toml`.

Alternative setup (venv + pip)

If you prefer not to use Poetry, create a virtualenv and install dependencies from `pyproject.toml` manually (or create a `requirements.txt` with pinned versions). Example:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
# install required packages (use the list from pyproject.toml)
pip install -r requirements.txt  # if you maintain one
pytest -q
```


Allure report 

```bash
poetry run allure generate allure-results -o allure-report --clean
poetry run allure open allure-report
```

Continuous Integration

Example GitHub Actions snippet (install using Poetry and run tests):

```yaml
- name: Install Poetry
	run: curl -sSL https://install.python-poetry.org | python3 -

- name: Install deps
	run: |
		poetry config virtualenvs.in-project true
		poetry install --no-interaction --no-ansi

- name: Run tests
	run: poetry run pytest -q
	env:
		APPIUM_SERVER_URL: ${{ secrets.APPIUM_SERVER_URL }}
```



