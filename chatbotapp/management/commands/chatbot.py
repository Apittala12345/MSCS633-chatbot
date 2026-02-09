"""
Terminal chatbot command:
  python manage.py chatbot --train
  python manage.py chatbot
"""

from django.core.management.base import BaseCommand
from chatbotapp.bot import get_bot, train_bot


class Command(BaseCommand):
    help = "Start a terminal chat session with a ChatterBot-powered bot."

    def add_arguments(self, parser):
        parser.add_argument(
            "--train",
            action="store_true",
            help="Train the bot before starting the chat loop.",
        )

    def handle(self, *args, **options):
        bot = get_bot()

        if options["train"]:
            self.stdout.write("Training bot... (first run may take a minute)")
            train_bot(bot)
            self.stdout.write("Training complete.\n")

        self.stdout.write("Terminal Chat Started")
        self.stdout.write("Type 'exit' or 'quit' to stop.\n")

        while True:
            user_text = input("user: ").strip()

            if user_text.lower() in {"exit", "quit"}:
                print("bot: Goodbye!")
                break

            if not user_text:
                continue

            response = bot.get_response(user_text)
            print(f"bot: {response}")
