FROM apache/airflow:2.6.0

USER root
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
    build-essential \
    && apt-get autoremove -yqq --purge \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

USER airflow
RUN pip install --no-cache-dir \
    mlflow==2.3.1 \
    scikit-learn \
    requests \
    pydantic
