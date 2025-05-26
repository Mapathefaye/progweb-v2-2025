from django import forms
from .models import Sequence, Enzyme

class SequenceUploadForm(forms.ModelForm):
    enzyme = forms.ModelChoiceField(
        queryset=Enzyme.objects.all(),
        required=False,
        empty_label="Aucune digestion"
    )


    class Meta:
        model = Sequence
        fields = ['file']
