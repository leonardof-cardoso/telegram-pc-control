# PC Control Bot

Um bot simples de Telegram para controlar algumas acoes do meu PC a distancia.

Hoje ele faz 3 coisas:

- desliga o computador
- reinicia o computador
- bloqueia a sessao do Windows

A ideia aqui e bem direta: deixar um bot leve, facil de rodar e facil de manter.

## Como funciona

O bot fica rodando no computador e esperando comandos enviados pelo Telegram. Quando recebe um comando autorizado, ele executa a acao no Windows.

Os comandos atuais sao:

- `/start`
- `/status`
- `/desligar`
- `/reiniciar`
- `/bloquear`

## Requisitos

- Windows
- Python 3 instalado
- um bot criado no Telegram pelo `@BotFather`

## Instalacao

Clone o projeto e instale a dependencia:

```bash
pip install -r requirements.txt
```

## Configuracao

O projeto usa variaveis de ambiente para nao deixar o token salvo no codigo.

### 1. Token do bot

No Telegram, crie o bot pelo `@BotFather` e copie o token.

No PowerShell:

```powershell
$env:TELEGRAM_BOT_TOKEN="SEU_TOKEN_AQUI"
```

### 2. User ID

Isso e opcional, mas recomendado.

Se voce definir o `TELEGRAM_USER_ID`, o bot so aceita comandos enviados pelo seu usuario do Telegram.

Para descobrir seu `user_id`, voce pode usar um bot como `@userinfobot`. Ele vai te responder com um numero, algo como:

```text
123456789
```

Depois disso:

```powershell
$env:TELEGRAM_USER_ID="123456789"
```

## Como rodar

Depois de configurar as variaveis:

```powershell
python bot_pc.py
```

Se estiver tudo certo, o terminal vai mostrar:

```text
Bot rodando...
```

Ai e so abrir o chat do seu bot no Telegram e mandar:

```text
/start
```

## Exemplo completo no PowerShell

```powershell
$env:TELEGRAM_BOT_TOKEN="SEU_TOKEN_AQUI"
$env:TELEGRAM_USER_ID="123456789"
python bot_pc.py
```

Se voce quiser testar sem travar por `user_id`, rode apenas com o token:

```powershell
$env:TELEGRAM_BOT_TOKEN="SEU_TOKEN_AQUI"
python bot_pc.py
```

## Como usar no Telegram

Com o bot rodando, abra o Telegram e converse com o seu bot.

Comandos disponiveis:

- `/start` mostra a lista de comandos
- `/status` confirma que o bot esta online
- `/desligar` desliga o PC
- `/reiniciar` reinicia o PC
- `/bloquear` bloqueia a sessao atual

## Deixar rodando sem abrir o VS Code

Tem um arquivo chamado `iniciar_bot.bat` para facilitar isso.

A ideia e:

1. preencher o token no `.bat`
2. testar o arquivo manualmente
3. configurar o `Agendador de Tarefas` do Windows para executar esse `.bat` ao iniciar o sistema ou ao fazer login

Se quiser, tambem da para adaptar depois para rodar como servico.

## Seguranca

Esse projeto mexe diretamente no computador, entao vale tomar alguns cuidados:

- nao suba token para o GitHub
- nao compartilhe o token com ninguem
- de preferencia use `TELEGRAM_USER_ID`
- se o token vazar, revogue no `@BotFather` e gere outro

O `.gitignore` ja foi configurado para ignorar arquivos sensiveis locais, como:

- `.venv`
- `.env`
- `iniciar_bot.bat`

## Estrutura do projeto

- `bot_pc.py`: codigo principal do bot
- `requirements.txt`: dependencia do projeto
- `iniciar_bot.bat`: atalho para iniciar o bot no Windows
- `.gitignore`: arquivos que nao devem ir para o GitHub

## Observacoes

Esse projeto foi pensado para ser simples mesmo. Nada de arquitetura complicada, nada de dependencia demais, nada de firula.

Se a ideia for so controlar o proprio PC com alguns comandos pelo Telegram, ele resolve bem.

## Licenca

Se voce for publicar no GitHub e quiser, pode depois adicionar uma licenca tipo MIT.
