In **Startup Command**, enter `gunicorn --bind=0.0.0.0 --timeout 600 app:app

1. In the web app, under **Settings > Environment variables** (or **Configuration > Application settings** in some portal layouts).
2. Select **Add** or **New application setting**.
3. Add the name `SCM_DO_BUILD_DURING_DEPLOYMENT` and value `true`.
4. Add another setting named `ENABLE_ORYX_BUILD` with value `true`.
5. Add `APP_MESSAGE` with value `Hello from App Service!`.
