# Pin the Airflow tag to the latest stable release you confirm on Docker Hub.
FROM apache/airflow:<PIN_VERSION>
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
ENV PYTHONPATH=/opt/airflow/src
