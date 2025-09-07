from flask import Flask, render_template
import pigpio

app = Flask(__name__)
pi = pigpio.pi()

SERVO_PIN = 18   # GPIO18 supports hardware PWM

if not pi.connected:
    raise Exception("Could not connect to pigpio daemon. Run: sudo systemctl start pigpiod")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/servo/<state>")
def servo(state):
    if state == "on":
        pi.set_servo_pulsewidth(SERVO_PIN, 2000)  # ~180°
    elif state == "off":
        pi.set_servo_pulsewidth(SERVO_PIN, 1000)  # ~0°
    return ("", 204)  # No content

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)