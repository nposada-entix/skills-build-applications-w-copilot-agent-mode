from django.core.management.base import BaseCommand
from octofit_tracker.models import User, Team, Activity, Leaderboard, Workout
from datetime import date

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **kwargs):
        # Eliminar datos existentes
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()

        # Equipos
        marvel = Team.objects.create(name='Marvel', description='Equipo Marvel')
        dc = Team.objects.create(name='DC', description='Equipo DC')

        # Usuarios
        tony = User.objects.create(name='Tony Stark', email='tony@marvel.com', team=marvel.name)
        steve = User.objects.create(name='Steve Rogers', email='steve@marvel.com', team=marvel.name)
        bruce = User.objects.create(name='Bruce Wayne', email='bruce@dc.com', team=dc.name)
        clark = User.objects.create(name='Clark Kent', email='clark@dc.com', team=dc.name)

        # Actividades
        Activity.objects.create(user=tony, type='Correr', duration=30, date=date(2023, 1, 1))
        Activity.objects.create(user=steve, type='Nadar', duration=45, date=date(2023, 1, 2))
        Activity.objects.create(user=bruce, type='Ciclismo', duration=60, date=date(2023, 1, 3))
        Activity.objects.create(user=clark, type='Correr', duration=50, date=date(2023, 1, 4))

        # Clasificación
        Leaderboard.objects.create(user=tony, points=120)
        Leaderboard.objects.create(user=steve, points=110)
        Leaderboard.objects.create(user=bruce, points=130)
        Leaderboard.objects.create(user=clark, points=140)

        # Entrenamientos
        Workout.objects.create(name='Push Ups', description='Flexiones', difficulty='Fácil')
        Workout.objects.create(name='Pull Ups', description='Dominadas', difficulty='Media')
        Workout.objects.create(name='Squats', description='Sentadillas', difficulty='Difícil')

        self.stdout.write(self.style.SUCCESS('Base de datos poblada con datos de prueba.'))
