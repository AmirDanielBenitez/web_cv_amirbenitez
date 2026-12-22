#!/bin/sh
set -e

echo 'Waiting for database...'
tries=0
until python manage.py check --database default >/dev/null 2>&1; do
    tries=$((tries + 1))
    if [ "$tries" -ge 30 ]; then
        # Sin ocultar la salida, para ver el error real en los logs
        python manage.py check --database default
        exit 1
    fi
    sleep 1
done

echo 'Applying migrations...'
python manage.py migrate --noinput

echo 'Running server...'
exec gunicorn --bind "0.0.0.0:${PORT:-8000}" --workers 1 --threads 4 web_cv_amirbenitez.wsgi:application
