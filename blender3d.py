#!/usr/bin/env python3
"""3D inserts for the mixed 2D + 3D "What if" Shorts (video maker v2, owner 2026-12-06: style refs = 3D cross-sections + 2D cartoons).
Renders short PNG sequences with Blender (pip package bpy, Cycles on CPU, no GPU needed); render.py plays them with the item
type 'clip' ({"type": "clip", "dir": "clips3d/<name>", "fps": 30, ...}).

    python3 blender3d.py <name> <outdir> [--res 540x960] [--samples 16] [--frames 120]

Scenes (clean clay/CAD look like the owner's reference #1: soft sun, haze, flat saturated materials, no outlines):
  throat   a 38 cm ring (a humpback's throat at full stretch) vs a simple diver figure that drifts in and bumps against it
  gulp     a cube of 50 m3 of sea water (= 50,000 kg) rises up next to a car and a person for scale, camera pulls back
"""
import math, os, sys
import bpy

name, out = sys.argv[1], sys.argv[2]
res = (sys.argv[sys.argv.index('--res') + 1] if '--res' in sys.argv else '540x960').split('x')
SAMPLES = int(sys.argv[sys.argv.index('--samples') + 1]) if '--samples' in sys.argv else 16
NF = int(sys.argv[sys.argv.index('--frames') + 1]) if '--frames' in sys.argv else 120
os.makedirs(out, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = SAMPLES; S.cycles.use_denoising = True
S.render.resolution_x, S.render.resolution_y = int(res[0]), int(res[1]); S.render.fps = 30
S.frame_start, S.frame_end = 1, NF
S.render.image_settings.file_format = 'PNG'; S.render.filepath = os.path.join(out, 'f_')
S.view_settings.view_transform = 'Standard'


def mat(name_, rgb, rough=0.55, alpha=1.0, emit=0.0, transmission=0.0):
    m = bpy.data.materials.new(name_); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    if transmission: b.inputs['Transmission Weight'].default_value = transmission; b.inputs['IOR'].default_value = 1.33
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    if emit: b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit
    return m


def hexrgb(h):
    h = h.lstrip('#'); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


def add(prim, m, **k):
    getattr(bpy.ops.mesh, 'primitive_' + prim + '_add')(**k); o = bpy.context.object; o.data.materials.append(m)
    bpy.ops.object.shade_smooth() if prim in ('uv_sphere', 'torus', 'cylinder') else None
    return o


def world(top, bottom, strength=1.0):
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; nt = w.node_tree
    bg = nt.nodes['Background']; tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color = (*bottom, 1); ramp.color_ramp.elements[1].color = (*top, 1)
    nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], ramp.inputs[0]); nt.links.new(ramp.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = strength


def sun(rot=(0.7, 0.2, 0.6), energy=3.5):
    bpy.ops.object.light_add(type='SUN', rotation=rot); bpy.context.object.data.energy = energy; bpy.context.object.data.angle = 0.3


def camera(loc, look, lens=35):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.data.lens = lens; S.camera = c
    bpy.ops.object.empty_add(location=look); t = bpy.context.object
    con = c.constraints.new('TRACK_TO'); con.target = t; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'
    return c, t


def key(o, attr, frames_vals, interp='BEZIER'):
    for f, v in frames_vals:
        setattr(o, attr, v); o.keyframe_insert(attr, frame=f)
    if o.animation_data and o.animation_data.action:
        try:
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = interp
        except AttributeError: pass


def person(x, y, z, scale=1.0, shirt='#06d6a0', skin='#f4c095'):
    """a simple capsule person ~1.75 m tall, parented to an empty so it can be moved as one"""
    bpy.ops.object.empty_add(location=(x, y, z)); root = bpy.context.object
    parts = [('cylinder', mat('shirt', hexrgb(shirt)), dict(radius=0.2, depth=0.6, location=(0, 0, 1.15))),
             ('uv_sphere', mat('skin', hexrgb(skin), 0.6), dict(radius=0.14, location=(0, 0, 1.6))),
             ('cylinder', mat('legs', hexrgb('#1d3557')), dict(radius=0.08, depth=0.85, location=(-0.1, 0, 0.42))),
             ('cylinder', mat('legs2', hexrgb('#1d3557')), dict(radius=0.08, depth=0.85, location=(0.1, 0, 0.42))),
             ('cylinder', mat('arm', hexrgb(shirt)), dict(radius=0.06, depth=0.6, location=(-0.27, 0, 1.12))),
             ('cylinder', mat('arm2', hexrgb(shirt)), dict(radius=0.06, depth=0.6, location=(0.27, 0, 1.12)))]
    for prim, m, k in parts:
        o = add(prim, m, **k); o.parent = root
    root.scale = (scale, scale, scale)
    return root


if name == 'throat':
    # underwater: deep blue haze, a fleshy 38 cm ring (the throat at full stretch) on a dark disc, a diver drifts in head first
    world(hexrgb('#4cc9f0'), hexrgb('#03045e'), 0.9); sun((0.9, 0.0, 0.3), 2.5)
    vol = bpy.data.worlds['w']   # light haze via a big volume cube
    bpy.ops.mesh.primitive_cube_add(size=40); fog = bpy.context.object; fm = bpy.data.materials.new('fog'); fm.use_nodes = True
    nt = fm.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF']); v = nt.nodes.new('ShaderNodeVolumePrincipled')
    v.inputs['Density'].default_value = 0.025; v.inputs['Color'].default_value = (*hexrgb('#48cae4'), 1)
    nt.links.new(v.outputs[0], nt.nodes['Material Output'].inputs['Volume']); fog.data.materials.append(fm)
    wall = add('cylinder', mat('wall', hexrgb('#9d4b5c'), 0.7), radius=1.6, depth=0.25, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0))
    ring = add('torus', mat('ring', hexrgb('#ff8fab'), 0.45), major_radius=0.22, minor_radius=0.03, location=(0, -0.13, 0), rotation=(math.pi / 2, 0, 0))
    hole = add('cylinder', mat('hole', (0.0, 0.0, 0.0), 1.0), radius=0.19, depth=0.27, location=(0, -0.01, 0), rotation=(math.pi / 2, 0, 0))
    for j in range(14):   # little bubbles rising
        b = add('uv_sphere', mat('bub%d' % j, (0.9, 0.97, 1.0), 0.05, transmission=1.0), radius=0.015 + 0.01 * (j % 3),
                location=(-0.6 + 0.09 * j, -0.6 - 0.05 * (j % 4), -0.9))
        key(b, 'location', [(1, b.location.copy()), (NF, (b.location.x + 0.1 * math.sin(j), b.location.y, 1.4 + 0.1 * (j % 5)))], 'LINEAR')
    p = person(0, -3.2, 0, 1.0, shirt='#06d6a0'); p.rotation_euler = (-math.pi / 2, 0, 0)   # lying flat, head first toward the ring (real scale)
    key(p, 'location', [(1, (0, -3.6, 0)), (55, (0, -1.78, 0)), (62, (0, -1.95, 0)), (NF, (0, -1.9, 0))])
    key(ring, 'scale', [(1, (1, 1, 1)), (55, (1, 1, 1)), (60, (1.12, 1.12, 1.0)), (68, (0.97, 0.97, 1)), (76, (1, 1, 1))])
    c, t = camera((3.2, -3.6, 1.4), (0, -1.0, 0), 30)
    key(c, 'location', [(1, (3.6, -4.4, 1.8)), (NF, (2.2, -2.6, 0.9))])

elif name == 'gulp':
    # sunny harbour: concrete ground, a car, a person, and a 3.68 m cube of sea water (50 m3 = 50,000 kg) growing out of the ground
    world(hexrgb('#90e0ef'), hexrgb('#caf0f8'), 1.0); sun((0.8, 0.25, 0.9), 4.0)
    add('plane', mat('ground', hexrgb('#d6ccc2'), 0.9), size=60)
    car = []
    body = add('cube', mat('car', hexrgb('#ef476f'), 0.35), size=1, location=(-3.6, 0, 0.7)); body.scale = (4.2, 1.8, 0.7); car.append(body)
    top = add('cube', mat('carw', hexrgb('#ef476f'), 0.35), size=1, location=(-3.8, 0, 1.3)); top.scale = (2.2, 1.6, 0.6)
    glass = add('cube', mat('glass', hexrgb('#1d3557'), 0.1), size=1, location=(-3.8, 0, 1.32)); glass.scale = (2.25, 1.55, 0.45)
    for wx in (-5.0, -2.2):
        for wy in (-0.9, 0.9):
            add('cylinder', mat('tyre', hexrgb('#22223b'), 0.8), radius=0.38, depth=0.25, location=(wx, wy, 0.38), rotation=(math.pi / 2, 0, 0))
    person(-0.6, 1.6, 0, 1.0, shirt='#06d6a0')
    edge = 3.68
    water = add('cube', mat('water', hexrgb('#4cc9f0'), 0.05, transmission=0.85), size=1, location=(2.6, 0, 0))
    key(water, 'scale', [(1, (edge, edge, 0.01)), (18, (edge, edge, 0.01)), (78, (edge, edge, edge))])
    key(water, 'location', [(1, (2.6, 0, 0.005)), (18, (2.6, 0, 0.005)), (78, (2.6, 0, edge / 2))])
    c, t = camera((4, -14, 2.5), (-0.5, 0, 1.6), 32)
    key(c, 'location', [(1, (3.0, -12, 1.8)), (NF, (6.0, -19, 4.0))])
    key(t, 'location', [(1, (-0.3, 0, 1.4)), (NF, (-0.5, 0, 2.0))])

else:
    raise SystemExit('unknown scene ' + name)

if '--still' in sys.argv:
    f = int(sys.argv[sys.argv.index('--still') + 1]); S.frame_start = S.frame_end = f
bpy.ops.render.render(animation=True)
print('done', out)
