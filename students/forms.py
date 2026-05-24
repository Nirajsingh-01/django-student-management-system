from django import forms
from . models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=["name",'email','course','age']

        widgets ={
            'name': forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Enter Full Name'

                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Enter Email'

                }
            ),

            'course': forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Enter Course'

                }
            ),

            'age': forms.NumberInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Enter Age',
                    'min':'10'

                }
            )

        }
        

    

