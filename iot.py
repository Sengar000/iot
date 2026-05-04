import RPi.GPIO as GPIO
from flask import Flask, render_template_string

app = Flask(__name__)

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

IN1, IN2 = 17, 18
IN3, IN4 = 22, 23
ENA, ENB = 25, 24

GPIO.setup([IN1, IN2, IN3, IN4, ENA, ENB], GPIO.OUT)

# PWM setup
pwm_left = GPIO.PWM(ENA, 1000)
pwm_right = GPIO.PWM(ENB, 1000)

pwm_left.start(70)   # speed %
pwm_right.start(70)

# --- FUNCTIONS ---
def stop():
    GPIO.output([IN1, IN2, IN3, IN4], 0)

def forward():
    GPIO.output(IN1, 0)
    GPIO.output(IN2, 1)
    GPIO.output(IN3, 1)
    GPIO.output(IN4, 0)

def backward():
    GPIO.output(IN1, 1)
    GPIO.output(IN2, 0)
    GPIO.output(IN3, 0)
    GPIO.output(IN4, 1)

def left():
    pwm_left.ChangeDutyCycle(50)
    pwm_right.ChangeDutyCycle(80)
    forward()

def right():
    pwm_left.ChangeDutyCycle(80)
    pwm_right.ChangeDutyCycle(50)
    forward()

# HTML UI
HTML = """
<h2>🚗 Speed Control Car</h2>
<a href="/forward"><button>Forward</button></a><br>
<a href="/left"><button>Left</button></a>
<a href="/stop"><button>Stop</button></a>
<a href="/right"><button>Right</button></a><br>
<a href="/backward"><button>Backward</button></a>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/forward')
def f():
    pwm_left.ChangeDutyCycle(70)
    pwm_right.ChangeDutyCycle(70)
    forward()
    return home()

@app.route('/backward')
def b():
    backward()
    return home()

@app.route('/left')
def l():
    left()
    return home()

@app.route('/right')
def r():
    right()
    return home()

@app.route('/stop')
def s():
    stop()
    return home()

app.run(host='0.0.0.0', port=5000)
