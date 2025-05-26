from django.core.management.base import BaseCommand
from core.models import Sequence
from Bio import SeqIO
from pathlib import Path

class Command(BaseCommand):
    help = "Importe toutes les séquences GenBank du dossier data/"

    def handle(self, *args, **kwargs):
        data_dir = Path("../data")
        if not data_dir.exists():
            self.stderr.write("Dossier '../data/' introuvable.")
            return

        gb_files = list(data_dir.glob("*.gb"))
        if not gb_files:
            self.stdout.write("Aucun fichier .gb trouvé dans '../data/'.")
            return

        for gb_file in gb_files:
            with gb_file.open("r", encoding="utf-8") as handle:
                record = SeqIO.read(handle, "genbank")
                seq, created = Sequence.objects.get_or_create(
                    name=record.name,
                    length=len(record.seq),
                    defaults={"file": None}
                )
                action = "Créé" if created else "Déjà présent"
                self.stdout.write(f"{action} : {seq.name} ({seq.length} bp)")
