from django.shortcuts import render, redirect
from .forms import SequenceUploadForm
from .models import Sequence, Task
from Bio import SeqIO
from io import TextIOWrapper
import tempfile
from core.utils import simulate_digestion
from core.gel import generate_gel_image

from django.core.files import File
import os

def home_redirect(request):
    return redirect('upload_sequence')

def upload_sequence(request):
    if request.method == 'POST':
        form = SequenceUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = request.FILES['file']

            # Sauvegarde temporaire pour parsing
            with tempfile.NamedTemporaryFile(delete=False, mode='wb+') as tmp:
                for chunk in uploaded_file.chunks():
                    tmp.write(chunk)
                tmp.seek(0)
                with open(tmp.name, 'r', encoding='utf-8') as handle:
                    record = SeqIO.read(handle, 'genbank')

            # Création de l'objet Sequence
            instance = form.save(commit=False)
            instance.name = record.name
            instance.length = len(record.seq)
            instance.save()

            # Simulation de digestion
            enzyme = form.cleaned_data.get('enzyme')
            sequence_str = str(record.seq)
            fragments = simulate_digestion(sequence_str, enzyme.pattern) if enzyme else [len(sequence_str)]
            print("Fragments simulés :", fragments)
            # Génération de l'image
            img_dir = os.path.join("media", "results")
            os.makedirs(img_dir, exist_ok=True)
            img_path = os.path.join(img_dir, f"gel_task_{instance.id}.png")
            generate_gel_image(fragments, img_path)

            # Création de la tâche + ajout de l’image
            with open(img_path, "rb") as f:
                task = Task.objects.create(
                    user=request.user if request.user.is_authenticated else None,
                    sequence=instance,
                    enzyme=enzyme,
                    digestion_result=fragments
                )
                task.result_image.save(os.path.basename(img_path), File(f), save=True)

            return redirect('upload_sequence')
    else:
        form = SequenceUploadForm()

    return render(request, 'upload.html', {'form': form})