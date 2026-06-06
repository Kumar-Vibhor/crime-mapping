import csv

from django.core.management.base import BaseCommand
from crimes.models import Crimei
from django.utils.dateparse import parse_datetime
from datetime import datetime

class Command(BaseCommand) :
 help = 'importing dataset'
 def handle(self,*args,**kwargs):

  batchsize = 5000
  crimebatch = []
  path = r'C:\Users\Omni book\Documents\crmap\Data\crimes.csv'
  with open(path,newline='',encoding='utf-8') as crimefile  :
    reader = csv.DictReader(crimefile)
    for row in reader :
        Latitude  = row.get("Latitude")
        Longitude  = row.get("Longitude")
        if not Latitude or not Longitude :
             continue
    
        try :
           
            crime = Crimei(crime_type = row.get('Primary Type','unknown'),description = row.get('Description',''),
                       latitute = float(Latitude),longitute = float(Longitude),crimecode = row.get('FBI Code','0'),
                      occuredat = datetime.strptime(row.get('Date','').strip(), "%m/%d/%Y  %I:%M:%S %p"),arreststatus=(row.get('Arrest','False')).lower()=='true')    
            crimebatch.append(crime)
            # print(len(crimebatch))
            # print(crime.occuredat)
            if batchsize<=len(crimebatch) :
             
              Crimei.objects.bulk_create(crimebatch,batch_size=batchsize)
              crimebatch = []   
                 
                
            

           

        except Exception as e :
            print('ERROR :',e)


    if crimebatch :
      Crimei.objects.bulk_create(crimebatch,batch_size = batchsize)
 