# Coletor (camada SOR)

Script Python que roda no Termux (no celular) e envia métricas do
dispositivo para o S3 em intervalos regulares, formando a camada bruta
(SOR / bronze) do pipeline.

## Instalação no Termux

```bash
pkg install python git -y
pkg install termux-api -y   # necessário também instalar o app "Termux:API" pela F-Droid
pip install -r requirements.txt

git clone https://github.com/Davi1412/pipeline_dados_cloud_itau.git
cd pipeline_dados_cloud_itau/collector

cp config.example.py config.py
nano config.py   # preencha AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY e BUCKET_NAME
```

## Executar

```bash
python3 coletor.py
```

Cada leitura é enviada como um objeto JSON para:

```
s3://<bucket>/sor/metrics/device=<id>/ano=AAAA/mes=MM/dia=DD/<uuid>.json
```

## Manter rodando em segundo plano

Para deixar coletando mesmo com a tela apagada (já configuramos
`termux-wake-lock` e isenção de otimização de bateria no app Termux):

```bash
nohup python3 coletor.py > coletor.log 2>&1 &
```

Para ver o log em tempo real:

```bash
tail -f coletor.log
```
