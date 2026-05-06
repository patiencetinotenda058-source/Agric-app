from collections import namedtuple

from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import FarmerStoryForm
from .models import FarmerStory


StoryPreview = namedtuple('StoryPreview', ['name', 'location', 'crop', 'question', 'message', 'created_at'])


def home(request):
    form = FarmerStoryForm(request.POST or None)
    crops = [
        {
            'name': 'Maize',
            'tip': 'Use good seed, plant at the right spacing, keep weeds away, and water regularly. Apply fertilizer after the first leaves appear.',
        },
        {
            'name': 'Tomato',
            'tip': 'Choose a sunny site, prepare the soil with compost, stake plants early, and remove lower leaves to prevent disease.',
        },
        {
            'name': 'Beans',
            'tip': 'Plant in well-drained soil, keep the soil moist, and harvest regularly to encourage more pods.',
        },
    ]

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Thank you. Your story was saved and will help other farmers.')
        return redirect('members:home')

    return render(request, 'members/home.html', {'form': form, 'crops': crops})


def stories(request):
    stories = FarmerStory.objects.all()
    if not stories.exists():
        stories = [
            StoryPreview(
                name='Grace',
                location='Mashonaland East',
                crop='Maize',
                question='How can I increase the number of maize plants and get a better harvest?',
                message='I planted maize but the crop is not enough. I need advice on spacing, fertilizer, and when to water to grow more maize.',
                created_at=timezone.now(),
            ),
            StoryPreview(
                name='Tafadzwa',
                location='Midlands',
                crop='Tomato',
                question='Why are my tomatoes not producing many fruits?',
                message='The plants are growing, but fruit production is low. I want to know how to care for them better and improve my harvest.',
                created_at=timezone.now(),
            ),
            StoryPreview(
                name='Rudo',
                location='Masvingo',
                crop='Beans',
                question='What is the best time to plant beans for a strong crop?',
                message='My beans are weak and not producing many pods. I would like help with planting time, watering, and soil care.',
                created_at=timezone.now(),
            ),
        ]
    return render(request, 'members/stories.html', {'stories': stories})
