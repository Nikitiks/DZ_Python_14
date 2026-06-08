from django import forms
from .models import Genre, Review, Film

class FilmForm(forms.Form):
    id=forms.CharField(required=False,widget=forms.widgets.HiddenInput())

    title_field = forms.CharField(label="Title", widget=forms.widgets.TextInput(attrs={"class":"validate"}))

    description_field = forms.CharField(label="Description", widget=forms.widgets.Textarea(attrs={"class":"materialize-textarea validate"}))

    dateCreation_field = forms.DateField(label="Date of creation",input_formats=["%Y-%m-%d %H:%M:%S", "%B %d, %Y", "%Y-%m-%d"], widget=forms.widgets.DateTimeInput(attrs={"class":"datepicker validate"}))

    country_field = forms.CharField(label="Country",widget=forms.widgets.TextInput(attrs={"class":"validate"}))

    image_field = forms.ImageField(label="Image", required=False)

    rating_field = forms.IntegerField(label="Rating", min_value=1, max_value=5, widget=forms.widgets.NumberInput(attrs={"type":"range"}))

    genre_field = forms.ModelMultipleChoiceField(
        queryset=Genre.objects.all(),
        label="Genre",
        widget=forms.CheckboxSelectMultiple(),
        required=True
    )

    def clean_rating(self):
        rating = self.cleaned_data['rating_field']
        if rating and not (1 <= rating <= 5):
            raise forms.ValidationError("Rating must be between 1 and 5")
        return rating


class ReviewForm(forms.Form):
    id=forms.CharField(required=False,widget=forms.widgets.HiddenInput())
    filmId=forms.CharField(required=False,widget=forms.widgets.HiddenInput())
    text_field = forms.CharField(widget=forms.widgets.Textarea(attrs={'class':'materialize-textarea validate'}))

class GenreForm(forms.Form):
    name_field = forms.CharField(label="Genre",widget=forms.widgets.TextInput(attrs={'class':'validate'}))


class FilmAdminForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = '__all__'


class ReviewAdminForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = '__all__'


class GenreAdminForm(forms.ModelForm):
    class Meta:
        model = Genre
        fields = '__all__'