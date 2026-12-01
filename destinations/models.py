from django.db import models

# Create your models here.
class Destination(models.Model):

    class Category(models.TextChoices):
        LAKE = "LAKE", "See"
        MOUNTAIN = "MOUNTAIN", "Berge"
        HIKING = "HIKING", "Wandern"
        CITY = "CITY", "Stadt"
        WATERFALL = "WATERFALL", "Wasserfall"
        KLAMM = "KLAMM", "Klamm"
        ATTRACTION = "ATTRACTION", "Sehenwürdigkeit"
        CASTLE = "CASTLE", "Schlösser"

    class Region(models.TextChoices):
        ALLGAEU = "ALLGAEU", "Allgäu"
        ZUGSPITZ = "ZUGSPITZ", "Zugspitz-Region"
        BERCHTESGADEN = "BERCHTESGADEN", "Berchtesgadener Land"
        CHIEMGAU = "CHIEMGAU", "Chiemgau"
        TOELZER_LAND = "TOELZER_LAND", "Tölzer Land"
        AMMERGAU = "AMMERGAU", "Ammergauer Alpen"
        FUENFSEELAND = "FUENFSEELAND", "Fünfseeland"
        BAYERISCHER_WALD = "BAYERISCHER_WALD", "Bayerischer Wald"
        FRANKEN = "FRANKEN", "Franken"
        RHOEN = "RHOEN", "Bayerische Rhön"
        OBERPFALZ = "OBERPFALZ", "Oberpfälzer Wald"
        TEGERNSEE = "TEGERNSEE", "Tegernsee-Schliersee"


    name = models.CharField(max_length = 200)
    slug = models.SlugField(unique = True)
    category = models.CharField(
        max_length = 50, 
        choices = Category.choices
    )
    
    address = models.CharField(max_length = 220, blank = True)
    region = models.CharField(
        max_length = 100,
        choices = Region.choices

    )
    latitude = models.FloatField(
            null = True, 
            blank = True
    )
    
    longitude = models.FloatField(
            null = True, 
            blank = True
    )

    description = models.TextField()
    image = models.ImageField(upload_to="destinations/", blank=True, null=True)

    

    def __str__(self):
        return self.name

class DestinationImage(models.Model):

    destination = models.ForeignKey(
        Destination, 
        on_delete = models.CASCADE,
        related_name = "images"
    )

    image = models.ImageField(
        upload_to="destinations/gallery/"
    )

    caption = models.CharField(
        max_length = 200, 
        blank = True
    )

    def __str__(self):
        return f"Image of {self.destination.name}"

