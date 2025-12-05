from build123d import *

HOLE = 75
T = 1.5
FRANGE = 7
START = 30
HEIGHT = 70
TAPER = 12
GAP = 3
BOT = 18

TUBE = 7.1
TUBE_LEN = 20

def cup():
    with BuildPart() as bp:
        add(frange())
        add(side())
        add(bottom())
    return bp.part


def frange():
    with BuildPart() as frange:
        with BuildSketch(Plane.ZX) as sk:
            with Locations((0, HOLE / 2 - T, 0)):
                # Polygon([
                #     (0 ,0),
                #     (FRANGE, 0),
                #     (0, FRANGE + T),
                #     (0, T),
                #     (0, 0)
                #     ], align=Align.MIN)
                Rectangle(T, FRANGE, align=Align.MIN)
            with Locations((0, HOLE / 2 - T, 0)):
                Rectangle(START, T, align=Align.MIN)
        revolve(sk.sketch)
    return frange.part

def side():
    with BuildPart() as side:
        with BuildPart() as solid:
            with BuildSketch(Plane.ZX) as sk:
                with Locations((START, HOLE / 2 - T - TAPER, 0)):
                    Polygon([
                        (0, TAPER),
                        (HEIGHT, 0),
                        (HEIGHT, T),
                        (0, T + TAPER),
                        (0, TAPER),
                    ], align=Align.MIN)
            revolve(sk.sketch)
        with BuildPart() as holes:
            with Locations((0, 0, START)):
                with PolarLocations(radius=HOLE / 2 - T - TAPER, count=30):
                    Box(TAPER + 40, GAP, HEIGHT / 3 - T, align=(Align.CENTER, Align.MIN, Align.MIN))
            with Locations((0, 0, START + HEIGHT / 3 + T)):
                with PolarLocations(radius=HOLE / 2 - T - TAPER, count=30):
                    Box(TAPER + 40, GAP, HEIGHT / 3 - T, align=(Align.CENTER, Align.MIN, Align.MIN))
            with Locations((0, 0, START + HEIGHT * 2 / 3 + T * 2)):
                with PolarLocations(radius=HOLE / 2 - T - TAPER, count=30):
                    Box(TAPER + 40, GAP, HEIGHT / 3 - T, align=(Align.CENTER, Align.MIN, Align.MIN))
        add(solid.part)
        add(holes.part, mode=Mode.SUBTRACT)
    return side.part

def bottom():
    with BuildPart() as bottom1:
        with BuildPart() as solid:
            with BuildSketch(Plane.ZX) as sk:
                with Locations((0, HOLE / 2 - TAPER - T - BOT, 0)):
                    Polygon([
                        (0, BOT),
                        (0, BOT + T),
                        (BOT, T),
                        (BOT, 0),
                    ], align=Align.MIN)
            revolve(sk.sketch.move(Location((0, 0, START + HEIGHT))))
        with BuildPart() as hole:
            with Locations((0, 0, START + HEIGHT + T)):
                with PolarLocations(0, 15):
                    Cylinder(HOLE / 2 - TAPER, BOT - 2 * T, 15, align=Align.MIN)
        add(solid.part)
        add(hole.part, mode=Mode.SUBTRACT)
    return bottom1.part