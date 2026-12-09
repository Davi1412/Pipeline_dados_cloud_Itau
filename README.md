# Pipeline de Dados em Nuvem — Reaproveitando um Celular Quebrado

Projeto de faculdade (disciplina de Computação em Nuvem) que reaproveita um
smartphone com touch e tela quebrados como nó de coleta de um pipeline de
dados ponta a ponta. A arquitetura e as ferramentas escolhidas replicam, em
escala reduzida, o stack de dados usado pelo Itaú Unibanco (Data Mesh, Kafka,
Spark, camadas de qualidade SOR/SOT/SPEC), com o objetivo duplo de:

1. Cumprir o trabalho acadêmico de reaproveitamento de hardware + nuvem.
2. Servir como peça de portfólio para uma vaga na área de dados.

## Status do projeto

- [x] Diagnóstico do hardware (celular com touch/tela quebrados, ainda saudável internamente)
- [x] Controle remoto do celular via PC (ADB + scrcpy), contornando a ausência de touch
- [x] Termux instalado, com SSH configurado e acessível pela rede local
- [x] Wake-lock e isenção de otimização de bateria configurados, para o serviço não cair
- [ ] Script de coleta (Python) rodando no celular
- [ ] Ingestão via Kafka
- [ ] Armazenamento em S3 (camadas bronze/silver/gold)
- [ ] Transformação com PySpark e dbt
- [ ] Orquestração (Airflow / Step Functions)
- [ ] Infraestrutura como código (Terraform)
- [ ] Dashboard final de resultados

## Motivação

O aparelho sofreu uma queda que quebrou a tela e o digitalizador de toque,
mas manteve o hardware interno (processador, memória, rede) funcional. Em vez
de descartá-lo, o projeto o transforma em um mini-servidor de baixo consumo,
contornando a ausência de interface de toque com controle remoto via ADB.

## Arquitetura

```
[Celular - produtor]          [PC - processamento]           [Nuvem - AWS]
Termux + script Python   -->  Kafka (ou Redpanda)       -->  S3 (bronze)
coleta: logs de rede,         PySpark (transformação)   -->  S3 (silver/gold, Parquet/Iceberg)
bateria, CPU, temp, rede      dbt (modelagem SQL)        -->  Athena (consulta)
                               Airflow ou Step Functions  -->  Terraform (infra como código)
                                                            -->  GitHub Actions (CI/CD)
```

Nomenclatura das camadas de dados inspirada no modelo usado pelo Itaú:
**SOR** (System of Record / bronze) → **SOT** (System of Truth / silver) →
**SPEC** (camada de especialização / consumo / gold).

### Por que esse stack

Antes de iniciar a implementação, foi feita uma pesquisa informal com
profissionais de dados do Itaú (via formulário próprio) para levantar quais
tecnologias são efetivamente usadas no dia a dia do banco. O resultado
confirmou o que a pesquisa pública já indicava (cases publicados pela
AWS/NTT DATA sobre a adoção de Data Mesh do Itaú): forte presença de
**Apache Kafka, AWS Glue, Amazon S3, Data Mesh, SQL/Athena, GitHub Actions e
Datadog**. Esse levantamento guiou as escolhas de ferramentas deste projeto,
documentado em [`docs/pesquisa-tecnologias.md`](docs/pesquisa-tecnologias.md).

## Como o celular foi preparado (sem touch funcional)

Documentado em detalhe em [`docs/setup-celular.md`](docs/setup-celular.md):

1. Reconhecimento do aparelho pelo PC via ADB (troca de cabo foi decisiva).
2. Desbloqueio e configuração inicial via mouse OTG (o touch não funciona).
3. Ativação da Depuração USB e, no caso específico deste aparelho Xiaomi/MIUI,
   desativação da "Otimização do MIUI" para permitir a injeção de
   toque/comandos via ADB.
4. Controle total da tela pelo PC via `scrcpy`.
5. Instalação do Termux (via F-Droid) e configuração de um servidor SSH,
   permitindo administrar o celular remotamente pela rede Wi-Fi local, sem
   depender mais da tela espelhada para tarefas de linha de comando.
6. Configuração de `termux-wake-lock` e isenção de otimização de bateria para
   manter os serviços ativos com a tela apagada.

## Estrutura do repositório

```
.
├── README.md
├── docs/
│   ├── setup-celular.md         # diário técnico: do touch quebrado ao SSH funcionando
│   ├── pesquisa-tecnologias.md  # metodologia e resultado da pesquisa com o Itaú
│   └── arquitetura.md           # decisões de arquitetura e justificativas
├── collector/                   # scripts Python que rodam no Termux (coleta)
├── kafka/                       # configuração do producer/consumer Kafka
├── spark_jobs/                  # jobs PySpark de transformação
├── dbt_project/                 # modelos SQL por camada (bronze/silver/gold)
├── terraform/                   # infraestrutura como código (S3, Athena, Glue)
├── orchestration/                # DAGs Airflow ou definições de Step Functions
└── dashboards/                   # dashboard final de resultados
```

## Hardware

- **Aparelho**: Xiaomi Redmi 9A (modelo M2006C3MII), Android 10
- **Estado**: tela e digitalizador de toque quebrados; demais componentes saudáveis
- **Armazenamento disponível**: ~18 GB livres de 64 GB

## Relatório acadêmico

A versão formal deste projeto, com introdução, justificativa teórica,
metodologia e conclusão no formato exigido pela disciplina, está no
documento Word entregue separadamente (não incluído neste repositório).

## Autor

Davi Souza da Silva
