from django.conf import settings
from django.db import models
from django.utils.text import slugify

from lendspace.models import TimeStampMixin


# Create your models here.


class Category(TimeStampMixin):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.name

class Listing(models.Model):
    class ConditionChoices(models.TextChoices):
        NEW = 'new', 'New'
        LIKE_NEW = 'like', 'Like new'
        GOOD = 'good', 'Good'
        FAIR = 'fair', 'Fair'
        POOR = 'poor', 'Poor'

    class StatusChoices(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PUBLISHED = 'published', 'Published'
        ARCHIVED = 'archived', 'Archived'

    class LendingTypeChoices(models.TextChoices):
        FREE = 'free', 'Free'
        PAID = 'paid', 'Paid'

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='listings',
    )
    title = models.CharField(max_length=50)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField()
    condition = models.CharField(
        max_length=4,
        choices=ConditionChoices.choices,
        default=ConditionChoices.FAIR
    )
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    lending_type = models.CharField(
        max_length=4,
        choices=LendingTypeChoices.choices,
    )
    daily_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    status = models.CharField(
        max_length=9,
        choices=StatusChoices.choices,
        default=StatusChoices.DRAFT
    )
    categories = models.ManyToManyField(
        Category,
        related_name='listings',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(f'{self.owner.username}-{self.title}')

            slug = base_slug
            counter = 2

            while Listing.objects.filter(slug=slug).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.owner.username}-{self.title}'



class ListingImage(models.Model):
    listing = models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name='listing_images',
    )
    image = models.ImageField(upload_to='listing_images')
    alt_text = models.CharField(max_length=150)
    position = models.PositiveIntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.listing.title}-{self.listing.slug}'


class Favourite(models.Model):
    listing = models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name='favourites',
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='favourites',
    )

    def __str__(self):
        return f'{self.user.username}-{self.listing.title}'

    class Meta:
        unique_together = ('listing', 'user')
