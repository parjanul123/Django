from django import forms

from employee.models import Employee


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'  # fieldurile pe care le dorim in formular

        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your first name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your last name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your email'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your age'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your salary'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'hire_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'manager': forms.Select(attrs={'class': 'form-select'}),
        }

    def clean(self):
        cleaned_data = self.cleaned_data
        # UNICITATE PE ADRESA DE EMAIL
        get_email = cleaned_data.get('email')
        check_email = Employee.objects.filter(email=get_email)
        if check_email:
            msg = f'This email is already registered.'
            self.add_error('email', msg)

        # UNICITATE PE FIRST NAME SI LAST NAME
        get_first_name = cleaned_data.get('first_name')
        get_last_name = cleaned_data.get('last_name')

        check_f_name_l_name = Employee.objects.filter(first_name=get_first_name, last_name=get_last_name)
        if check_f_name_l_name:
            msg = f'This first name and last name are already registered.'
            self.add_error('first_name', msg)
            self.add_error('last_name', msg)


        return cleaned_data


class EmployeeUpdateForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['email', 'age', 'manager']

        widgets = {
            # 'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your first name'}),
            # 'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your last name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your email'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your age'}),
            # 'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Please enter your salary'}),
            # 'gender': forms.Select(attrs={'class': 'form-select'}),
            # 'hire_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'manager': forms.Select(attrs={'class': 'form-select'}),
        }