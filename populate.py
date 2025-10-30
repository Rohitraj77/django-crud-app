import os 
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fvbcrudproject.settings')
django.setup()
from faker import Faker
from myapp.models import student
f=Faker()
def generate(n):
	for i in range(n):
		fname=f.name()
		fage=f.random_int(min=35,max=60)
		fdob=f.date_of_birth()
		fmarks=f.random_int(min=45,max=90)
		fplace=f.address()
		femail=f.email()
		e=student.objects.get_or_create(name=fname,age=fage,dob=fdob,marks=fmarks,place=fplace,email=femail)
generate(20)