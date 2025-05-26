from django.core.management.base import BaseCommand
from core.models import Enzyme
from pathlib import Path

class Command(BaseCommand):
    help = "Importe les enzymes depuis data/enzymes.txt"

    def handle(self, *args, **kwargs):
        file_path = Path("../data/enzymes.txt")
        if not file_path.exists():
            self.stderr.write("Fichier '../data/enzymes.txt' introuvable.")
            return

        count = 0
        with file_path.open("r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    try:
                        name, pattern = line.strip().split()
                        _, created = Enzyme.objects.get_or_create(name=name, pattern=pattern)
                        if created:
                            self.stdout.write(f"Ajouté : {name} ({pattern})")
                            count += 1
                        else:
                            self.stdout.write(f"Déjà présent : {name}")
                    except ValueError:
                        self.stderr.write(f"Ligne ignorée (format incorrect) : {line.strip()}")

        self.stdout.write(f"{count} enzymes importées.")
