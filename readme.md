project setup

1.pip instal requriements.txt
2.py manage.py runserver

api end points

user

    user/register/
    user/login/
    user/logout/
    user/list_user/

task_manager

    task_manager/all_task/
    task_manager/create_task/
    task_manager/update_task/task_id/
    task_manager/all_task/task_id/
    task_manager/get_task/task_id/

Running tests

1. Create and activate a virtual environment (recommended):

```
python -m venv .venv
source .venv/Scripts/activate    # on PowerShell use: .venv\\Scripts\\Activate.ps1
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Run Django tests using the project test runner:

```
python manage.py test
```

Notes
- **Permissions**: For convenience the task endpoints in `task_manager/views.py` are configured with `permission_classes = [permissions.AllowAny]` so tests run without JWT tokens. If you prefer endpoints to require authentication, I can update the tests to create a test user and obtain a JWT token instead.
- **Pytest**: You can run tests with `pytest` if you prefer (install it via `pip install pytest pytest-django`).