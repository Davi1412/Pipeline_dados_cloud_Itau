# Pesquisa de tecnologias usadas no Itaú

Antes de definir o stack técnico do projeto, foi conduzida uma pesquisa
informal com profissionais que atuam (ou atuaram) em áreas de dados do Itaú
Unibanco, com o objetivo de validar — com informação de primeira mão — quais
tecnologias realmente aparecem no dia a dia do banco, para alinhar o escopo
deste projeto acadêmico com o que o mercado (e esse empregador-alvo em
específico) efetivamente usa.

## Metodologia

1. Levantamento inicial de tecnologias públicas associadas ao Itaú, a partir
   de cases publicados pela AWS, NTT DATA e vagas abertas (Kafka, Data Mesh,
   AWS Glue, Spark, Terraform, Airflow, dbt, entre outras).
2. Construção de um formulário próprio (artefato interativo com banco de
   dados compartilhado), organizando as tecnologias por categoria:
   Ingestão/Streaming, Armazenamento, Processamento, Modelagem e
   transformação, Orquestração, Arquitetura e governança, Cloud e
   infraestrutura, CI/CD e observabilidade, Linguagens e bancos.
3. Cada categoria incluía uma opção **"Outros"** (campo livre) e uma opção
   **"Não trabalho com esse tema"**, para não forçar respostas fora da
   realidade do respondente.
4. Coleta de respostas apresentando o formulário pessoalmente a
   profissionais da área (devido a limitações de compartilhamento do
   artefato na ferramenta usada, o formulário foi preenchido com o
   respondente presente, em vez de enviado remotamente).

## Resultado (primeira leva de respostas)

Com as primeiras 5 respostas coletadas, o padrão já confirmou fortemente a
expectativa inicial:

**Citadas por unanimidade (5/5):**
- Apache Kafka
- AWS Step Functions
- Amazon S3
- AWS Glue
- SQL (Athena / Presto / Spark SQL)
- Data Mesh
- AWS (geral)
- GitHub / GitHub Actions
- Datadog

**Muito citadas (4/5):**
- Parquet
- Amazon EMR
- Camadas SOR / SOT / SPEC
- Data Lake
- Governança de dados / catálogo
- CloudWatch
- Python
- SQL (como linguagem/banco)

**Citadas na metade ou mais (3/5):**
- Apache Spark / PySpark
- Apache Hive
- Terraform (IaC)
- Databricks

**Citadas pontualmente (1-2 respostas):**
AWS Kinesis, Apache Iceberg, Delta Lake, Google BigQuery, Google Cloud
Platform, Apache Airflow, Cloudera, Arquitetura Medallion, Data Lakehouse,
CloudFormation, PostgreSQL.

**Tecnologias citadas em "Outros" (fora da lista original):**
LangFuse, Go, DynamoDB.

## Impacto no projeto

Esse resultado confirmou a escolha do stack do projeto, descrita em
[`arquitetura.md`](arquitetura.md): Kafka para ingestão, S3/Parquet para
armazenamento, PySpark/Glue para processamento, SQL/Athena e camadas
SOR/SOT/SPEC para modelagem, e GitHub Actions para CI/CD — todos
confirmados como os mais citados pelos profissionais entrevistados.

> Nota: a coleta de respostas está em andamento; este documento será
> atualizado conforme mais profissionais participarem da pesquisa.
