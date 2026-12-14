"""DAG da Semana 1: baixa o arquivo COTAHIST (B3) de um ano.

O ano vem do parametro `year` (padrao 1995, um arquivo pequeno de ~5 MB).
Como o download e idempotente, rodar de novo com o mesmo ano nao baixa de novo.
"""

from __future__ import annotations

from airflow.sdk import dag, task, Param

from market_pipeline.config import RAW_DIR
from market_pipeline.ingest.b3_cotahist import download_cotahist


@dag(
    dag_id="b3_cotahist_download",
    schedule=None,  # so roda quando voce dispara manualmente
    params={"year": Param(1995, type="integer", minimum=1986, maximum=2026)},
    tags=["semana1", "b3"],
)
def b3_cotahist_download():
    @task
    def download(year: int) -> str:
        path = download_cotahist(year, RAW_DIR)
        return str(path)

    download(year="{{ params.year }}")


b3_cotahist_download()
