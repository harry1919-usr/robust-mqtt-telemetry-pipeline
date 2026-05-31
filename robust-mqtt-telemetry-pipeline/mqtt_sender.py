import time
import sys
import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "datacenter/iot/demo_multiplier"

# Use a flag to track connection state globally
IS_CONNECTED = False

def on_connect(client, userdata, flags, rc):
    global IS_CONNECTED
    if rc == 0:
        print("[INFO] Successfully connected to MQTT Broker!")
        IS_CONNECTED = True
    else:
        print(f"[ERROR] Connection failed with code {rc}")
        IS_CONNECTED = False

def on_disconnect(client, userdata, rc):
    global IS_CONNECTED
    print("[WARNING] Internet or Broker disconnected. Waiting to reconnect...")
    IS_CONNECTED = False

def main():
    global IS_CONNECTED
    
    try:
        input_num = float(input("Enter a number to multiply and send: "))
        payload_value = input_num * 2
    except ValueError:
        print("[ERROR] Please enter a valid number.")
        sys.exit(1)

    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect

    # Start the background loop FIRST so it can handle async connection retries
    client.loop_start()

    print(f"[INFO] Prepared payload: {input_num} x 2 = {payload_value}")
    
    while True:
        if not IS_CONNECTED:
            print(f"[INFO] Attempting to connect to {BROKER}...")
            try:
                # connect_async tells Paho to keep trying in the background
                client.connect_async(BROKER, PORT, keepalive=60)
            except Exception as e:
                print(f"[RETRY] Network unreachable ({e}). Retrying in 5 seconds...")
            
            time.sleep(5)
            continue # Skip publishing until connected

        # If connected, try to publish
        try:
            result = client.publish(TOPIC, str(payload_value), qos=1)
            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                print(f"[SUCCESS] Sent {payload_value} to topic '{TOPIC}'")
            else:
                print("[RETRY] Message could not send. Packet buffered.")
        except Exception as e:
            print(f"[WARNING] Publish failed: {e}")
            
        time.sleep(5)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[INFO] Exiting cleanly...")
        sys.exit(0)