# FusionMecto growth strategy (from Dec 10, 2026)

## Why this plan
Data from the first 4 days: reels reached 112–312 people each, carousels reached 0–2 (new account, few
followers). Viewers watched reels for about 6–10 seconds. So: **4 short reels a day, no carousels**, all in one
series called **"Engineering in 15 seconds"** (numbered parts, so people follow for the next one).

## Daily output: 4 reels, one per pillar
| Slot (IST) | Pillar |
|---|---|
| 08:00 | 1st pillar of the day |
| 13:00 | 2nd pillar |
| 18:00 | 3rd pillar |
| 21:00 | 4th pillar |

Pillars: **Electronics & Arduino · Mechanical & machines · Robotics · AI & machine learning**.
Rotate the order every day so each pillar gets the prime evening slots in turn:
day A = Electronics, Mechanical, Robotics, AI; day B = Mechanical, Robotics, AI, Electronics; and so on.

## Reel styles: 3 short + 1 explainer a day (from Dec 24; weekly review of Dec 22)
Short reels beat explainers on reach AND saves per reel two reviews in a row (Dec 20 and Dec 22),
but Robotics explainers were 3 of 3 hits (1,090–1,232 reach, most saves). So the style now follows the pillar, not the slot:
| Pillar | Style |
|---|---|
| Robotics | EXPLAINER (~25–29 s, "Engineering explained"), in whatever slot Robotics lands that day |
| Electronics & Arduino · Mechanical & machines · AI & machine learning | SHORT (~15 s, "Engineering in 15s") |
Slots (08:00, 13:00, 18:00, 21:00 IST) and the daily pillar rotation stay the same.
Dec 27 review: kept 3 + 1 (short won reach again but saves were a tie). Robotics explainers: no robot-arm topics for now, aim for 20–24 s. Part numbers stay one shared series.
(Dec 16–23 used 2 + 2 by slot: 08:00/18:00 short, 13:00/21:00 explainer.)

### EXPLAINER reels: explain it like a good teacher, step by step
Render with `--style explainer`, DURATION 24–29 s. Every caption has a `label`. Structure (adjust timings to the topic):
- 0–3 s  **THE QUESTION** – the hook, the machine already moving (use LEARNINGS.md hook rules: break a belief).
- 3–8 s  **1 · WHAT IT IS** – name the part/idea in plain words; highlight it on screen (glow, arrow or outline).
- 8–13 s **2 · HOW IT WORKS** – show the mechanism moving, one cause → effect at a time, with labels on the parts.
- 13–18 s **3 · THE MATH** – the formula appears and its numbers fill in live from the animation.
- 18–23 s **4 · REAL EXAMPLE** – a real product or lab value students know (Arduino part, bike, phone, motor).
- 23–28 s **5 · TIP** – a common mistake, viva/interview line, or project tip; then the one-tap comment question.
Captions: max ~90 characters each so they fit in 3 lines; simple words, one idea per caption.
Visuals must point at what the caption is talking about at that moment (highlight, arrow, zoom or colour change).

## What every reel must do (SHORT reels; explainers follow the structure above)
1. **Second 0–1:** something already moving + a question or surprising claim as the hook (max ~40 chars).
2. **By second 3:** show the answer or the key number. Assume most people leave around second 6–10.
3. **11–14 s of animation** (plus a 1.2 s end card), about 15 s in total.
4. **One idea only**, with a real number or formula computed live on screen.
5. **End:** a reason to replay or comment (a question, a "try this", a surprising last number).
6. Practical and correct: show the real machine or circuit working, never text slides.

## Captions
- First line = keywords people search, then the hook: "Ohm's law explained ⚡ Why birds don't get shocked".
- 2–4 short lines: the answer, one real number, one practical tip or exam/viva use.
- A call to action: "Follow for part #N+1" + one question to comment on.
- **4–5 focused hashtags only**, e.g. #ohmslaw #electronics #engineeringstudents #engineeringin15seconds #fusionmecto.

## Reel formats (never the same format twice in a row within a pillar)
Inside view (X-ray) · Live experiment · Side by side · What happens if…? · Build it step by step ·
Slow motion · Real-life scene · Formula comes alive · Myth vs fact · "Guess the number" (answer shown at the end).

## Topic backlog (go top to bottom in each pillar, basic → advanced; skip anything already in content/)

### Electronics & Arduino
Why your ESP32 resets when Wi-Fi turns on (≈300 mA spikes, add a 470 µF capacitor) · Why your robot dies on a 9 V battery (internal resistance, voltage sag under motor current) · Why your servo twitches on USB power (500 mA USB limit vs servo stall current) · 
Why an Arduino pin dies when it drives a motor directly (40 mA limit) · Why the 5 V regulator gets hot on 12 V input (P = ΔV × I) · Why a servo makes your Arduino reset (current spike, voltage dip) · Why a sensor reads nonsense without a common ground · Why 3.3 V cannot fully turn on some MOSFETs (logic level) ·
Ohm's law with an LED · Series vs parallel bulbs · Why a fuse blows · Capacitor charging (RC time) · How a diode blocks current ·
Transistor as a switch · Relay clicking a lamp on · PWM dimming an LED · Potentiometer as a voltage divider · How a multimeter measures current ·
Pull-up resistor and a button · Debouncing a button · Analog read (ADC) of a sensor · H-bridge reversing a motor · Servo pulse widths ·
Stepper motor step sequence · Ultrasonic sensor with Arduino · IR line sensor · I2C: two chips talking · UART bits on a wire ·
Battery mAh: how long will it last? · Buck converter idea · Why 3.3 V vs 5 V matters · Short circuit: what really happens · Earthing and why the third pin exists ·
How a phone charger negotiates fast charging · Op-amp as an amplifier · 555 timer blinking · Interrupts vs polling · ESP32 sending data over Wi-Fi

### Mechanical & machines
Double a shaft's diameter: how much stronger? (8× strength, 16× twist stiffness) · Why a bolt loosens by itself (vibration) · What happens if a motor has no bearing · Lever and moment · Pulley system lifting a load · Why bearings reduce friction · Belt vs chain drive · Four-stroke engine cycle ·
Crank–slider turning motion into rotation · Cam and follower · Hydraulic press (Pascal's law) · Pneumatic cylinder · Spring stiffness (Hooke's law) ·
Stress and strain: why beams bend · Centre of gravity and tipping · Flywheel storing energy · Differential in a car turning a corner · Clutch engaging ·
Brake disc and pads · Screw jack lifting a car · Torque wrench · Heat expansion in railway tracks · CNC cutting path ·
3D printer layer by layer · Welding heat zone · Fatigue failure (why paper clips break) · Planetary gearbox · Turbine blades and pressure ·
Refrigerator cycle · Car suspension and damping · Bicycle stability · Vibration and resonance · Gear ratio and torque (done on day 3: only a new angle)

### Robotics
Why a robot arm shakes when it stops fast (inertia, acceleration limit) · Why a robot arm cannot reach close to its own base (workspace, dead zone) · Why a fully stretched arm suddenly jerks (singularity, joint speed shoots up) · Why a robot arm droops when it stretches out (torque = load × distance) · Why a servo jitters when it should hold still · Why the wheels spin but the robot does not move (traction limit) ·
Why a robot overshoots the line (no PID) · Why a robot can't stop instantly (braking distance) · Same PWM on both motors, but the robot drives in a curve · Sense–think–act loop (done on day 4: only a new angle) · Line follower robot · Obstacle-avoiding robot · Differential drive turning · Wheel encoders counting distance ·
Robot arm joints and degrees of freedom · Gripper types · Forward kinematics of a 2-link arm · Inverse kinematics: reaching a point · Servo vs stepper vs DC for robots ·
PID keeping a robot on the line · Balancing robot (inverted pendulum) · Robot vacuum mapping a room · SLAM in simple words · LiDAR scanning ·
Drone motor directions and yaw · How a quadcopter hovers · Legged robot gait · Humanoid balance (centre of mass) · Industrial robot pick-and-place cycle time ·
Conveyor + sensor sorting by colour · Collaborative robots and safety stop · Path planning around obstacles (A*) · Odometry drift · ROS nodes and topics ·
Mars rover rocker-bogie · Soft robots · Swarm robots · Exoskeletons · Warehouse robots

### AI & machine learning
Why does AI miss a car at night (low light, training data has few night images) · Why does AI see a person in a poster (false positive, confidence threshold 0.5 vs 0.8) · 
Why 99% accuracy can be useless (1% fraud, model says "no fraud" always) · 100% training score = red flag (overfitting) · Precision vs recall: why a cancer test must not miss · AI vs ML vs DL really means · One artificial neuron deciding · How a neural network learns (gradient descent) · Training vs testing data · Overfitting shown with dots ·
Linear regression line fitting · Classification boundary · K-means clustering points · Decision tree splitting · Confusion matrix in 15 s ·
How a CNN sees edges · Face detection boxes · Object detection on a road · How a chatbot predicts the next word · Tokens and context window ·
Recommendation systems (why YouTube knows you) · Reinforcement learning: robot learns by reward · AI on a microcontroller (TinyML) · Predictive maintenance from vibration data · Anomaly detection in sensor data ·
Speech to text waveform · Self-driving perception stack · Sensor fusion (camera + radar) · Bias in AI data · Prompt vs fine-tune ·
Digital twin of a machine · AI in agriculture (crop disease) · AI quality inspection in a factory · Edge vs cloud AI · Skills for AI + hardware engineers

When a pillar's list is finished, add new topics at the same or higher level (never repeat).
Read LEARNINGS.md (written by the weekly review) and do more of what performs best.
