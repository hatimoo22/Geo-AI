FROM python:3.10-slim

RUN apt-get update && apt-get install -y \
    gdal-bin libgdal-dev python3-gdal \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY . /app

RUN pip install --upgrade pip
RUN pip install .

EXPOSE 8000

CMD ["uvicorn", "flood_risk_geoai.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
