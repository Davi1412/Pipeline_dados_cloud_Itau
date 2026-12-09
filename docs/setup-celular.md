# Preparando um celular sem touch como mini-servidor

Este documento registra, em ordem cronológica, como um Xiaomi Redmi 9A
(modelo M2006C3MII, Android 10) com a tela e o digitalizador de toque
quebrados por uma queda foi transformado em um mini-servidor controlável
remotamente — sem nunca precisar tocar fisicamente na tela.

## 1. Diagnóstico inicial

O aparelho caiu e teve a tela e o touch danificados, mas o hardware interno
(processador, memória, conectividade) permaneceu funcional. Isso o torna um
candidato viável para reaproveitamento como nó de coleta de dados em um
pipeline de computação em nuvem, desde que seja possível controlá-lo sem
depender da tela física.

## 2. Primeira tentativa: reconhecimento via cabo USB

A primeira tentativa foi conectar o celular ao PC e usar o **ADB** (Android
Debug Bridge) para controlá-lo via software, contornando o touch quebrado.

Problemas encontrados, nessa ordem:

1. `adb devices` retornava lista vazia (`List of devices attached`, sem
   nenhum aparelho).
2. O Gerenciador de Dispositivos do Windows mostrava **"Dispositivo USB
   Desconhecido (Falha na Solicitação de Descritor de Dispositivo)"**.
3. Testado com um segundo celular (funcional) no mesmo cabo/porta: também
   não reconheceu — isso isolou o problema como **cabo USB de má
   qualidade** (muitos cabos vendidos apenas carregam, sem os fios de dados),
   não um defeito físico do aparelho quebrado.
4. Trocando para um cabo USB de melhor qualidade, o PC passou a reconhecer
   o aparelho fisicamente, mas o `adb devices` ainda não o listava — porque,
   por padrão, o Android conecta em modo "somente carregamento", e trocar
   para "Transferência de arquivos" exige navegar por um menu na tela, o
   que não era possível sem o touch.

**Lição**: antes de suspeitar do hardware danificado, descarte problemas de
cabo/porta testando com outro aparelho conhecido.

## 3. Contornando a ausência de touch: mouse OTG

Para navegar nas configurações do Android sem tocar na tela, foi usado um
adaptador **OTG (On-The-Go)** com um mouse USB comum:

1. Identificação do tipo de porta do aparelho (micro-USB / tipo B, por ser
   um modelo mais antigo — não USB-C).
2. Aquisição do adaptador correto (USB-A fêmea para micro-USB macho).
3. Conexão do mouse via adaptador: um cursor passou a aparecer na tela
   quebrada, permitindo navegação normal mesmo sem o touch.

## 4. Ativando a Depuração USB

Com o mouse funcional, foi possível:

1. Desbloquear a tela.
2. Ir em *Configurações > Sobre o telefone* e tocar 7 vezes na versão do
   MIUI para liberar as **Opções do desenvolvedor**.
3. Ativar a **Depuração USB**.
4. Conectar no PC e autorizar o computador no popup de confirmação (via
   mouse).

Nesse ponto, `adb devices` já reconhecia o aparelho, mas como
**`unauthorized`** até a confirmação manual ser feita; depois de autorizado,
passou a aparecer como **`device`**.

## 5. Obstáculo específico do MIUI: comandos simulados bloqueados

Mesmo autorizado, o `scrcpy` espelhava a tela corretamente, mas **cliques e
atalhos de teclado enviados pelo PC não tinham efeito nenhum** no celular.

Causa: o MIUI (customização Android da Xiaomi) bloqueia, por padrão, a
injeção de eventos de toque/teclado vindos via ADB, como medida de
segurança. A solução exigiu uma de duas alternativas:

- **Opção usada**: desativar **"Otimização do MIUI"** dentro das Opções do
  desenvolvedor (com reinicialização do aparelho).
- **Alternativa**: ativar "Depuração USB (Configurações de segurança)",
  que no entanto exige um chip (SIM) físico inserido e ativo, como medida
  antifurto do fabricante.

Após desativar a otimização do MIUI, o `scrcpy` passou a responder
corretamente a cliques e atalhos de teclado, dando controle total do
aparelho pelo PC.

## 6. Instalação do Termux

Com o controle remoto funcional, o próximo passo foi instalar um ambiente
Linux dentro do Android:

1. Instalação do **F-Droid** (loja de apps alternativa) — necessária porque
   o Termux saiu oficialmente da Play Store e não recebe mais atualizações
   por lá.
2. Instalação do **Termux** via F-Droid.
3. Dentro do Termux:

   ```bash
   pkg update && pkg upgrade -y
   pkg install openssh -y
   passwd        # define uma senha de acesso
   sshd          # inicia o servidor SSH
   ifconfig      # obtém o IP local do aparelho (ex: 192.168.18.3)
   whoami        # obtém o nome do usuário (ex: u0_a406)
   ```

4. A partir do PC, conexão remota via SSH (porta padrão do Termux é
   **8022**, não 22):

   ```bash
   ssh -p 8022 u0_a406@192.168.18.3
   ```

A partir desse ponto, o celular passou a ser administrável inteiramente
pelo terminal do PC, sem depender do `scrcpy` para tarefas de linha de
comando.

## 7. Mantendo o serviço estável

Para evitar que o Android suspenda os processos do Termux quando a tela
apaga:

```bash
pkg install termux-api -y
termux-wake-lock
```

E, na interface do Android (via `scrcpy`): *Configurações > Apps > Termux >
Bateria* → alterado de "Otimizado"/"Restrito" para **"Sem restrições"**.

## 8. Armazenamento disponível

Checado em *Configurações > Armazenamento*: 45,9 GB ocupados de 64 GB,
restando **~18 GB livres** — espaço confortável para o Termux, um ambiente
Linux via `proot-distro` e os serviços do pipeline (que juntos não devem
ultrapassar poucos GB).

## Resumo do caminho percorrido

| Problema | Causa | Solução |
|---|---|---|
| `adb devices` vazio | Cabo USB sem fios de dados | Trocar o cabo |
| PC não reconhece o aparelho | Confirmado isolando com 2º celular | Cabo de melhor qualidade |
| Sem como navegar nas configurações | Touch físico quebrado | Mouse via adaptador OTG |
| Cliques do `scrcpy` não funcionavam | Restrição de segurança do MIUI | Desativar "Otimização do MIUI" |
| Termux sumindo em segundo plano | Otimização de bateria do Android | `termux-wake-lock` + app sem restrições |

## Ferramentas usadas nesta etapa

- [ADB / Platform Tools](https://developer.android.com/tools/releases/platform-tools)
- [scrcpy](https://github.com/Genymobile/scrcpy)
- [F-Droid](https://f-droid.org/)
- [Termux](https://termux.dev/)
