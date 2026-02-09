"""
bot.py
Reusable chatbot setup for Django terminal client.
"""

from pathlib import Path
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Project root folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Store the bot's learning data in a local SQLite file
BOT_DB = BASE_DIR / "chatbot.sqlite3"


def get_bot() -> ChatBot:
    """Create and return a configured ChatBot instance."""
    bot = ChatBot(
        "MSCS633Bot",
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        database_uri=f"sqlite:///{BOT_DB}",
        logic_adapters=[
            {
                "import_path": "chatterbot.logic.BestMatch",
                "default_response": "Sorry, I didn't understand that. Can you rephrase?",
                "maximum_similarity_threshold": 0.95,
            }
        ],
        read_only=False,
    )
    return bot


def train_bot(bot: ChatBot) -> None:
    """Train the bot using English conversation corpora."""
    trainer = ChatterBotCorpusTrainer(bot)
    trainer.train(
        "chatterbot.corpus.english.greetings",
        "chatterbot.corpus.english.conversations",
    )
