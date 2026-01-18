import numpy as np


def get_trace_OLD(x, y, z, face):
    """Returns a list of tuples (x, y, z, face), where face is an int
    between 0 and 5:

           +
         --|--
        + 0|1 +
        |--|--|
        |5 + 2|
        |--|--|
        + 4|3 +
         --|--
           +

    Examples:

        >>> get_trace_OLD(0, 0, 0, 0)

        >>> get_trace_OLD(2, 2, 2, 0)

        >>> get_trace_OLD(2, 2, 2, 1)

        >>> get_trace_OLD(2, 2, 2, 2)

    """
    TRI_PIXEL_TRANSITIONS = (
        (-1,  0,  0, 2),
        ( 0, -1,  0, 5),
        ( 0, -1,  0, 4),
        ( 0,  0, -1, 1),
        ( 0,  0, -1, 0),
        (-1,  0,  0, 3),
    )
    trace = []
    while x >= 0 and y >= 0 and z >= 0:
        trace.append((x, y, z, face))
        addx, addy, addz, face = TRI_PIXEL_TRANSITIONS[face]
        x += addx
        y += addy
        z += addz
    return trace


def get_trace(x, y, z, face):
    """Returns a list of tuples (x, y, z, face), where face is an int
    between 0 and 5:

           +
         --|--
        + 0|1 +
        |--|--|
        |5 + 2|
        |--|--|
        + 4|3 +
         --|--
           +

    Examples:

        >>> get_trace(0, 0, 0, 0)

        >>> get_trace(2, 2, 2, 0)

        >>> get_trace(2, 2, 2, 1)

        >>> get_trace(2, 2, 2, 2)

    """
    # PROBABLY TODO: instead of generating a list, we can probably generate
    # the list's Nth value directly, via some kind of formula...
    trace = []
    while x >= 0 and y >= 0 and z >= 0:
        trace.append((x, y, z, face))
        addx, addy, addz, face = TRI_PIXEL_TRANSITIONS[face]
        x += addx
        y += addy
        z += addz
    return trace


def get_traces(xsize, ysize, zsize):
    """Get one trace for every triangular pixel.
    Returns a list of tuples (rx, ry, tri_type, trace)
    ...where tri_type is either 'l' for a left-pointing triangle, or 'r'
    for a right-facing one."""

    traces = []

    x = xsize - 1
    for y in range(ysize):
        for z in range(zsize):
            rx, ry = render_point(x, y, z)
            traces.append((rx + 2, ry + 1, 'l', get_trace(x, y, z, 2)))
            traces.append((rx, ry + 2, 'r', get_trace(x, y, z, 3)))

    y = ysize - 1
    for x in range(xsize):
        for z in range(zsize):
            rx, ry = render_point(x, y, z)
            traces.append((rx, ry + 2, 'l', get_trace(x, y, z, 4)))
            traces.append((rx - 2, ry + 1, 'r', get_trace(x, y, z, 5)))

    z = zsize - 1
    for x in range(xsize):
        for y in range(ysize):
            rx, ry = render_point(x, y, z)
            traces.append((rx, ry, 'l', get_trace(x, y, z, 0)))
            traces.append((rx, ry, 'r', get_trace(x, y, z, 1)))

    return traces


def render_point(x, y, z):
    """Converts a 3d point in cube-tile space to a 2d point in pixel space,
    suitable for rendering "triangular pixels".
    A cube-tile is rendered as 6 triangular pixels:

           +
         --|--
        +  |  +
        |--|--|
        |  X  |
        |--|--|
        +  |  +
         --|--
           +

    """
    return (
        x * 2 - y * 2,
        z * -2 + x + y,
    )
