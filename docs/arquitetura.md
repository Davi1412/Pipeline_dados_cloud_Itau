# Arquitetura e decisões técnicas

## Visão geral

```
[Celular - produtor]          [PC - processamento]           [Nuvem - AWS]
Termux + script Python   -->  Kafka (ou Redpanda)       -->  S3 (bronze)
coleta: logs de rede,         PySpark (transformação)   -->  S3 (silver/gold, Parquet/Iceberg)
bateria, CPU, temp, rede      dbt (modelagem SQL)        -->  Athena (consulta)
                               Airflow ou Step Functions  -->  Terraform (infra como código)
                                                            -->  GitHub Actions (CI/CD)
```

## Camadas de dados

Inspiradas na nomenclatura usada pelo Itaú em sua plataforma de dados
(documentada publicamente em cases com a AWS):

- **SOR** (System of Record) — dados brutos, como recebidos da fonte
  (equivalente à camada *bronze* do Medallion). Aqui ficam os logs crus
  coletados pelo celular.
- **SOT** (System of Truth) — dados tratados, validados e deduplicados
  (equivalente a *silver*).
- **SPEC** (camada de especialização) — dados agregados e prontos para
  consumo analítico (equivalente a *gold*).

## Por que cada ferramenta foi escolhida

| Etapa | Ferramenta | Justificativa |
|---|---|---|
| Ingestão | Apache Kafka | Citada por 100% dos profissionais entrevistados do Itaú; adequado para ingestão quase em tempo real |
| Armazenamento | Amazon S3 + Parquet | S3 citado por 100%; Parquet por 80% — formato colunar eficiente para consultas analíticas |
| Processamento | PySpark / AWS Glue | Spark citado por 60%, Glue por 100% — processamento distribuído padrão de mercado |
| Modelagem | dbt + SQL (Athena) | SQL via Athena citado por 100%; dbt permite versionar transformações como código |
| Orquestração | Airflow / Step Functions | Ambos citados pelos profissionais; Airflow mais comum fora do Itaú, Step Functions é a opção nativa AWS usada internamente |
| Infraestrutura | Terraform | Citado por 60%; permite reprodutibilidade total do ambiente |
| CI/CD | GitHub Actions | Citado por 100% |
| Observabilidade | CloudWatch / Datadog | Ambos citados por 80%+ |

A metodologia completa da pesquisa que embasou essa tabela está em
[`pesquisa-tecnologias.md`](pesquisa-tecnologias.md).

## Restrições de hardware

O celular (Redmi 9A, Android 10, processador de entrada) não suporta
Docker nem Kubernetes nativamente — o kernel do Android não oferece os
recursos necessários sem root e kernel customizado, o que foi descartado
por risco e complexidade. Por isso, o celular atua **apenas como produtor
de dados** (coleta via Termux + Python), enquanto o processamento pesado
(Kafka, Spark, etc.) roda no PC ou na nuvem.

## Comparação de custo/desempenho (planejada)

Uma seção do relatório acadêmico vai comparar o consumo de energia e o
desempenho do celular reaproveitado contra uma VM em nuvem equivalente
(ex: AWS EC2 t3.micro / Oracle Cloud Free Tier), usando as métricas
coletadas pelo próprio pipeline (CPU, memória, temperatura, throughput de
mensagens).
