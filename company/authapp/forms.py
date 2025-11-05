from django import forms
from .models import Enrollment

class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        exclude = ['timeStamp']

    def __init__(self, *args, **kwargs):
        # Accept extra param: editable=False for view/edit
        is_edit = kwargs.pop('is_edit', False)
        super().__init__(*args, **kwargs)

        if is_edit:
            # Make fields disabled (not editable in HTML form)
            self.fields['paymentstatus'].disabled = True
            self.fields['price'].disabled = True
            self.fields['DueDate'].disabled = True
            self.fields['timeStamp'] = forms.DateTimeField(
                initial=self.instance.timeStamp if self.instance else None,
                disabled=True,
                required=False,
                label='Joining Date'
            )
        else:
            # If not edit mode, don't show timestamp at all
            self.fields.pop('timeStamp', None)
