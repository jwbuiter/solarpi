Solar PI
========

Required packages
-----------------

*gpiozero
*requests

Setup
-----
Place solarpi_config.json in `/boot` and configure as necessary.
Test application by running `sudo ./service.py` to see if there are warnings/errors.

Install service:
`sudo cp solarpi.service /etc/systemd/system`
`sudo systemctl enable solarpi`