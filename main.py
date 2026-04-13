import serial, time
import store

SERIAL_PORT = '/dev/cu.usbserial-140'
BAUD_RATE = 9600
storage = store.Store()

if __name__ == "__main__":
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)
        print("Connected to arduino board")

        while True:
            if ser.in_waiting > 0:
                temperature = ser.readline().decode('utf-8')[14:18].rstrip()
                storage.log(temperature)

    except serial.SerialException as e:
        print(f"Could not connect to arduino board: {e}")
    
    except store.StorageException as e:
        print(f"Error: {e}")

    except KeyboardInterrupt:
        print("Closing connection")

    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()
            print("Disconnected from arduino board")