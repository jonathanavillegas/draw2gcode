(nametag)
(Machine)
(  vendor: Vevor)
(  model: Generic 3-axis Router)
(  description: This machine has XYZ axis on the Head)
(T2 D=0.0625 CR=0 - ZMIN=-0.125 - flat end mill)
$X
G92 X0 Y0 Z0
G90 G94
G17
G20
(When using Fusion for Personal Use, the feedrate of rapid)
(moves is reduced to match the feedrate of cutting moves,)
(which can increase machining time. Unrestricted rapid moves)
(are available with a Fusion Subscription.)
G28 G91 Z0
G90

(2D Contour4)
T2
S10000 M3
G17 G90 G94
G54
G0 Z0.6
G0 X1.5063 Y-0.55
G1 Z0.2 F15
Z0.0125 F13.33
Z-0.1188
Y-0.5497 Z-0.1207 F15
Y-0.5488 Z-0.1224
Y-0.5474 Z-0.1238
Y-0.5457 Z-0.1247
Y-0.5437 Z-0.125
Y-0.5375
X1.5059 Y-0.5356
X1.5051 Y-0.5338
X1.5037 Y-0.5324
X1.5019 Y-0.5316
X1.5 Y-0.5312
X-1.5
G2 X-1.5312 Y-0.5 I0 J0.0312
G1 Y0.5
G2 X-1.5 Y0.5312 I0.0313 J0
G1 X1.5
G2 X1.5312 Y0.5 I0 J-0.0312
G1 Y-0.5
G2 X1.5 Y-0.5312 I-0.0313 J0
G1 X1.4981 Y-0.5316
X1.4963 Y-0.5324
X1.4949 Y-0.5338
X1.4941 Y-0.5356
X1.4937 Y-0.5375
Y-0.5437
Y-0.5457 Z-0.1247
Y-0.5474 Z-0.1238
Y-0.5488 Z-0.1224
Y-0.5497 Z-0.1207
Y-0.55 Z-0.1188
Z2 F35

G1 X0 Y0
M5
M30
