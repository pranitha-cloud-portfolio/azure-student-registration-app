
#!/bin/bash

echo "Starting Student Registration API..."

exec gunicorn \
    --bind 0.0.0.0:8000 \
    --workers 2 \
    --timeout 600 \
    app:app
