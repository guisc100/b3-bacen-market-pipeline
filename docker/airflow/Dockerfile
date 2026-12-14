# Imagem oficial do Airflow, versao fixada (ultima estavel confirmada no Docker Hub: 3.4.1).
FROM apache/airflow:3.4.1-python3.12
# O build usa a raiz do repositorio como contexto, por isso o requirements.txt fica acessivel aqui.
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
ENV PYTHONPATH=/opt/airflow/src
