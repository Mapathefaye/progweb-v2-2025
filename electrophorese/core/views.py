from django.shortcuts import render, redirect, get_object_or_404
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
            generate_gel_image(fragments, img_path, sequence_name=instance.name, sequence_length=instance.length)

            # Création de la tâche + ajout de l’image
            task = Task(
                user=request.user if request.user.is_authenticated else None,
                sequence=instance,
                enzyme=enzyme,
                digestion_result=fragments
            )

            # Génère l'image et l'attache à la tâche AVANT le save()
            with open(img_path, "rb") as f:
                task.result_image.save(os.path.basename(img_path), File(f), save=False)

                task.save()

            # Maintenant task.id existe
            return redirect('task_detail', task_id=task.id)
    else:
        form = SequenceUploadForm()

    return render(request, 'upload.html', {'form': form})

def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    # Protection : seuls les utilisateurs concernés y accèdent
    if task.user and task.user != request.user and not request.user.is_staff:
        return redirect('upload_sequence')

    return render(request, 'task_detail.html', {'task': task})

from django.contrib.auth.decorators import login_required

@login_required
def my_tasks(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, './core/my_tasks.html', {'tasks': tasks})

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('upload_sequence')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})