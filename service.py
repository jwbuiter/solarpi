#!/usr/bin/python3

import datetime as dt
from datetime import datetime
from gpiozero import LED
import json
import requests
import time

PWR_LED='/sys/class/leds/PWR/brightness'
ACT_LED='/sys/class/leds/ACT/brightness'

try:
  with open('/boot/solarpi_config.json') as f:
    config = json.load(f)
except FileNotFoundError:
  print("WARNING: Config file not found, falling back to default")
  with open('solarpi_config.json.template') as f:
    config = json.load(f)

with open(ACT_LED, 'w') as led:
  led.write('1')

relay = LED(config['gpio'])
interval_minutes = config['interval']

def set_output(enabled):
  relay.value = enabled
  with open(PWR_LED, 'w') as led:
    led.write(str(enabled))

while True:
  try:
    r = requests.get(config['api'] + config['project'], headers= {'X-API-Key': config['key']})
    if r.status_code != 200:
      raise Exception("")

    response = r.json()
    response_time = datetime.strptime(response['timestamp'], '%Y-%m-%d %H:%M:%S')
    set_output(response['curtailment_value'])

    next_time = response_time - dt.timedelta(minutes=response_time.minute % interval_minutes, seconds=response_time.second, microseconds=response_time.microsecond) + dt.timedelta(minutes=interval_minutes)
    time.sleep((next_time - response_time).seconds)
  except Exception as e:
    print(e)
    time.sleep(60)

  
