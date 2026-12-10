#!/usr/bin/env python3
"""
Coletor de métricas do celular (camada SOR - dados brutos).

Roda dentro do Termux, coleta métricas do dispositivo (CPU, memória,
bateria, rede) em intervalos regulares e envia cada leitura como um
objeto JSON para o Amazon S3, na camada bruta (SOR / bronze).

Uso:
    python3 coletor.py

Configuração: copie config.example.py para config.py e preencha com
suas credenciais AWS e nome do bucket. config.py NÃO deve ser commitado
(já está no .gitignore).
"""

import json
import subprocess
import time
import uuid
from datetime import datetime, timezone

import boto3
import psutil

try:
    import config
except ImportError:
    raise SystemExit(
        "Arquivo config.py não encontrado. Copie config.example.py para "
        "config.py e preencha suas credenciais AWS antes de rodar."
    )

INTERVALO_SEGUNDOS = getattr(config, "INTERVALO_SEGUNDOS", 60)
BUCKET_NAME = config.BUCKET_NAME
AWS_REGION = getattr(config, "AWS_REGION", "us-east-2")
DEVICE_ID = getattr(config, "DEVICE_ID", "redmi9a-01")


def get_battery_info():
    """Lê informações de bateria via termux-api (requer o app Termux:API)."""
    try:
        result = subprocess.run(
            ["termux-battery-status"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        return json.loads(result.stdout)
    except Exception as exc:  # termux-api pode não estar instalado/ativo
        return {"error": str(exc)}


def collect_metrics():
    """Monta um registro de métricas do dispositivo no instante atual."""
    cpu_percent = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    net = psutil.net_io_counters()
    battery = get_battery_info()

    return {
        "id": str(uuid.uuid4()),
        "device_id": DEVICE_ID,
        "coletado_em": datetime.now(timezone.utc).isoformat(),
        "cpu_percent": cpu_percent,
        "memoria_percent": mem.percent,
        "memoria_disponivel_mb": round(mem.available / (1024 * 1024), 2),
        "rede_bytes_enviados": net.bytes_sent,
        "rede_bytes_recebidos": net.bytes_recv,
        "bateria": battery,
    }


def upload_to_s3(s3_client, record: dict):
    """Envia um registro para o S3, particionado por data (camada SOR)."""
    now = datetime.now(timezone.utc)
    key = (
        f"sor/metrics/device={record['device_id']}/"
        f"ano={now:%Y}/mes={now:%m}/dia={now:%d}/"
        f"{record['id']}.json"
    )
    s3_client.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=json.dumps(record, ensure_ascii=False).encode("utf-8"),
        ContentType="application/json",
    )
    return key


def main():
    s3 = boto3.client(
        "s3",
        region_name=AWS_REGION,
        aws_access_key_id=config.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=config.AWS_SECRET_ACCESS_KEY,
    )

    print(f"Coletor iniciado. Enviando métricas a cada {INTERVALO_SEGUNDOS}s "
          f"para s3://{BUCKET_NAME}/sor/metrics/")

    while True:
        try:
            record = collect_metrics()
            key = upload_to_s3(s3, record)
            print(f"[{record['coletado_em']}] enviado: {key}")
        except Exception as exc:
            print(f"Erro na coleta/envio: {exc}")

        time.sleep(INTERVALO_SEGUNDOS)


if __name__ == "__main__":
    main()
