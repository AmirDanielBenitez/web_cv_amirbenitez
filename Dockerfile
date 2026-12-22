FROM python:3.10
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends gettext && rm -rf /var/lib/apt/lists/*
WORKDIR /code
COPY requirements.txt /code/
RUN pip install -r requirements.txt
COPY . /code/

# Valores de relleno: collectstatic no usa la clave ni S3
RUN SECRET_KEY=build USE_S3=False python manage.py collectstatic --noinput

CMD ["sh", "/code/entrypoint.sh"]
