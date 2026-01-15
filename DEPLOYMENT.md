# Deployment Instructions for PythonAnywhere

## Preparing for Production

### 1. Database Migration Process

#### To preserve your existing Gejala and Rule data:

1. **Dump your current data locally:**
   ```bash
   python manage.py dumpdata core.Gejala core.Aturan --output=initial_data.json
   ```

2. **Transfer the dump file to PythonAnywhere**

3. **On PythonAnywhere, after setting up your project:**
   ```bash
   python manage.py loaddata initial_data.json
   ```

#### Alternative approach for all data:
```bash
# Dump all data (excluding auth permissions and contenttypes)
python manage.py dumpdata --exclude auth.permission --exclude contenttypes > full_data.json
```

### 2. Static Files Setup

The project is configured to work with PythonAnywhere:

- Static files will be collected to `staticfiles` directory
- WhiteNoise is configured to serve static files in production
- Run this command after deployment:
  ```bash
  python manage.py collectstatic --noinput
  ```

### 3. Environment Variables

Set the following environment variables on PythonAnywhere:

- `DEBUG=False` (to disable debug mode in production)
- Your database settings if using a different database

### 4. Requirements

The project includes all necessary requirements in `requirements.txt`, including WhiteNoise for static file serving.

### 5. Settings Configuration

The settings are already configured for PythonAnywhere:

- `ALLOWED_HOSTS` includes `marsadotcom.pythonanywhere.com`
- Static files settings are properly configured
- Security settings are production-ready
- WhiteNoise middleware is added for efficient static file serving