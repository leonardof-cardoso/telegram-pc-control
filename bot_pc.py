import logging
import os
import subprocess
from typing import Final

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes


TOKEN_ENV: Final[str] = "TELEGRAM_BOT_TOKEN"
USER_ID_ENV: Final[str] = "TELEGRAM_USER_ID"

COMMANDS: Final[dict[str, tuple[str, ...]]] = {
    "desligar": ("shutdown", "/s", "/t", "0"),
    "reiniciar": ("shutdown", "/r", "/t", "0"),
    "bloquear": ("rundll32.exe", "user32.dll,LockWorkStation"),
}

HELP_TEXT: Final[str] = (
    "Comandos disponiveis:\n"
    "/start - mostra esta mensagem\n"
    "/status - confirma que o bot esta online\n"
    "/desligar - desliga o computador\n"
    "/reiniciar - reinicia o computador\n"
    "/bloquear - bloqueia a sessao do Windows"
)


def get_token() -> str:
    token = os.getenv(TOKEN_ENV, "").strip()
    if not token:
        raise RuntimeError(
            f"Defina a variavel de ambiente {TOKEN_ENV} com o token do seu bot."
        )
    return token


def get_allowed_user_id() -> int | None:
    raw_user_id = os.getenv(USER_ID_ENV, "").strip()
    if not raw_user_id:
        return None

    try:
        return int(raw_user_id)
    except ValueError as exc:
        raise RuntimeError(
            f"A variavel {USER_ID_ENV} precisa conter apenas numeros."
        ) from exc


async def is_authorized(update: Update, allowed_user_id: int | None) -> bool:
    user = update.effective_user
    chat = update.effective_chat
    message = update.effective_message

    if user is None or chat is None or message is None:
        return False

    if allowed_user_id is None:
        return True

    if user.id == allowed_user_id:
        return True

    await message.reply_text("Voce nao tem permissao para usar este bot.")
    logging.warning("Acesso negado para user_id=%s", user.id)
    return False


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    allowed_user_id = context.application.bot_data["allowed_user_id"]
    if not await is_authorized(update, allowed_user_id):
        return

    await update.effective_message.reply_text(HELP_TEXT)


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    allowed_user_id = context.application.bot_data["allowed_user_id"]
    if not await is_authorized(update, allowed_user_id):
        return

    await update.effective_message.reply_text("Bot online e pronto para receber comandos.")


async def run_system_command(
    update: Update, context: ContextTypes.DEFAULT_TYPE, command_name: str
) -> None:
    allowed_user_id = context.application.bot_data["allowed_user_id"]
    if not await is_authorized(update, allowed_user_id):
        return

    command = COMMANDS[command_name]
    feedback = {
        "desligar": "Desligando o computador...",
        "reiniciar": "Reiniciando o computador...",
        "bloquear": "Bloqueando a sessao...",
    }

    await update.effective_message.reply_text(feedback[command_name])

    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError:
        logging.exception("Falha ao executar o comando %s", command_name)
        await update.effective_message.reply_text("Nao consegui executar esse comando.")


async def desligar(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await run_system_command(update, context, "desligar")


async def reiniciar(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await run_system_command(update, context, "reiniciar")


async def bloquear(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await run_system_command(update, context, "bloquear")


def build_application() -> Application:
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO,
    )

    token = get_token()
    allowed_user_id = get_allowed_user_id()

    application = Application.builder().token(token).build()
    application.bot_data["allowed_user_id"] = allowed_user_id

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("status", status))
    application.add_handler(CommandHandler("desligar", desligar))
    application.add_handler(CommandHandler("reiniciar", reiniciar))
    application.add_handler(CommandHandler("bloquear", bloquear))

    return application


def main() -> None:
    application = build_application()
    print("Bot rodando...")
    application.run_polling()


if __name__ == "__main__":
    main()
