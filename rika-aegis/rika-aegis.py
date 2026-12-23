import serial
import time
# ---- settings -----
port_name = "COM7"
speed = 900
# DONT FORGET TO CHANGE FOR JOINT
limits = {1: (415, 1400),    # waist_hinge
          2: (0, 4000),      # waist_rotate
          3: (700, 4000),    # chest_pitch
          4: (600, 1900)}   # head_yaw
def send_to_servo(ser, servo_id, address, data_bytes):
    length = len(data_bytes) + 3
    body = [servo_id, length, 0x03, address] + list(data_bytes)         #packet: ID,length,command(3= write), address, data
    total = sum(body)
    checksum = 255 - (total % 256)              #flip bits check when troubleshoot
    packet = bytes([0xFF, 0xFF] + body + [checksum])      #packet starts 2 0xFF bytes
    ser.write(packet)
    ser.flush()
    time.sleep(0.01)
    ser.reset_input_buffer()                #dont forget to delete if needed troubleshoot
for j in limits:
    print("servo", j, "allowed", limits[j][0], "to", limits[j][1])
ser = serial.Serial(port_name, 1000000, timeout=0.05)
while True:
    cmd = input("joint then position 0-4095 (example 4 1000), q to quit: ").split()
    if cmd and cmd[0] == "q":
        break
    if len(cmd) != 2 or cmd[0] not in ["1", "2", "3", "4"]:
        print("try something like 4 1000")
        continue
    try:
        target_position = int(cmd[1])
    except ValueError:
        print("position has to be a whole number")
        continue
    servo_id = int(cmd[0])
    min_position, max_position = limits[servo_id]
    #angle constraint
    if target_position < min_position:
        target_position = min_position
        print("below min limit, going to min")
    if target_position > max_position:
        target_position = max_position
        print("above max limit, going to max")
    send_to_servo(ser, servo_id, 0x2E, speed.to_bytes(2, "little"))
    send_to_servo(ser, servo_id, 0x2A, target_position.to_bytes(2, "little"))   #set pos 0x2A address needs 2 bytes
    send_to_servo(ser, servo_id, 0x28, bytes([1]))                              #torque on 0x28
    print("servo", servo_id, "going to", target_position)
ser.close()