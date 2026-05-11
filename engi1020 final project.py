from engi1020.arduino.api import*
from time import sleep

def buzzer_alert():
    buzzer_frequency(5, 400)
    sleep(1)
    buzzer_stop(5)

def water_plant():
    servo_set_angle(9, 90)
    sleep(1) 
    servo_set_angle(9, 0)

def update_display(moisture, status):
    rgb_lcd_clear()
    rgb_lcd_print(f"Moisture: {moisture}%", 0, 0)
    rgb_lcd_print(status, 1, 0)
    if moisture < 30:
        rgb_lcd_colour(255, 0, 0)
    else:
        rgb_lcd_colour(0, 255, 0)
 
servo_set_angle(9, 0)

while True:
    moisture = int(analog_read(1) * 100/890)
    motion_detected = analog_read(2)
        
    if moisture < 5:
        buzzer_alert()
        rgb_lcd_colour(255, 0, 0)
        water_plant()
        status = "Refill water!"
        
    elif moisture > 5 and moisture < 80:
        water_plant()
        status = "Watering..."
        
    elif moisture > 80:
        servo_set_angle(9, 0)
        status = "Soil Moisture OK"
        
    if motion_detected > 10:
        update_display(moisture, status)
        sleep(5)
        rgb_lcd_clear()
        
    else:
        rgb_lcd_clear()
        rgb_lcd_colour(0, 0, 0)
        
    sleep(5)

