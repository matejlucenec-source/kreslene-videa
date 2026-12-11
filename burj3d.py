#!/usr/bin/env python3
"""3D shots for 'How the Burj Khalifa was built' (fully 3D video, owner 2026-12-11). Blender (bpy) Workbench engine on CPU:
clean clay/CAD look (studio light, soft shadows, cavity), transparent background (render.py draws the sky gradient behind).

    python3 burj3d.py <shot> <outdir> [--res 1920x1080] [--frames 90] [--still N] [--vertical]

1 unit = 10 m for city/tower shots; close-up shots say their own scale. Facts used for sizes: 828 m total, concrete to ~585 m,
spire 200+ m, Y plan (three wings around a hexagonal core) with spiralling setbacks, raft 3.7 m on ~190 piles (1.5 m x 43 m).
"""
import math, os, sys, random
import bpy

shot, out = sys.argv[1], sys.argv[2]
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
VERT = '--vertical' in sys.argv
res = arg('--res', '720x1280' if VERT else '1280x720').split('x')
NF = int(arg('--frames', '90'))
os.makedirs(out, exist_ok=True)
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'BLENDER_WORKBENCH'
sh = S.display.shading
sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_shadows = True; sh.shadow_intensity = 0.45
sh.show_cavity = True; sh.cavity_type = 'BOTH'; sh.cavity_ridge_factor = 0.6; sh.cavity_valley_factor = 1.0
try: sh.studio_light = 'outdoor.sl'
except Exception: pass
S.display.light_direction = (0.45, -0.35, 0.82); S.display.shadow_shift = 0.05
S.render.film_transparent = True
S.display.render_aa = '5'
S.render.resolution_x, S.render.resolution_y = int(res[0]), int(res[1]); S.render.fps = 30
S.frame_start, S.frame_end = 1, NF
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.filepath = os.path.join(out, 'f_')
S.view_settings.view_transform = 'Standard'

_M = {}
def mat(h, alpha=1.0):
    key_ = (h, alpha)
    if key_ in _M: return _M[key_]
    h2 = h.lstrip('#'); rgb = tuple((int(h2[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))
    m = bpy.data.materials.new(h); m.diffuse_color = (*rgb, alpha); m.roughness = 0.6
    if alpha < 1: m.blend_method = 'BLEND' if hasattr(m, 'blend_method') else None
    _M[key_] = m; return m


def add(prim, col, alpha=1.0, smooth=False, **k):
    getattr(bpy.ops.mesh, 'primitive_' + prim + '_add')(**k); o = bpy.context.object; o.data.materials.append(mat(col, alpha))
    if smooth or prim in ('uv_sphere', 'torus', 'cylinder', 'cone', 'ico_sphere'): bpy.ops.object.shade_smooth()
    return o


def box(x, y, z, sx, sy, sz, col, rot=0.0, alpha=1.0, base=True):
    """a box with its origin at the bottom centre (so scaling z grows it upward)"""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.5)); o = bpy.context.object
    bpy.ops.object.transform_apply(location=True); o.location = (x, y, z if base else z - sz / 2)
    o.scale = (sx, sy, sz); o.rotation_euler = (0, 0, rot); o.data.materials.append(mat(col, alpha)); return o


def cyl(x, y, z, r, h, col, verts=24, alpha=1.0, r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=1, location=(0, 0, 0.5))
    else: bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=1, location=(0, 0, 0.5))
    o = bpy.context.object; bpy.ops.object.transform_apply(location=True); o.location = (x, y, z); o.scale = (1, 1, h)
    o.data.materials.append(mat(col, alpha)); bpy.ops.object.shade_smooth(); return o


def key(o, attr, fv, interp='BEZIER'):
    for f, v in fv:
        setattr(o, attr, v); o.keyframe_insert(attr, frame=f)
    ad = o.animation_data
    if ad and ad.action:
        try:
            for fc in ad.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = interp
        except AttributeError:
            try:
                for lay in ad.action.layers:
                    for st in lay.strips:
                        for cb in st.channelbags:
                            for fc in cb.fcurves:
                                for kp in fc.keyframe_points: kp.interpolation = interp
            except Exception: pass


def camera(loc, look, lens=35):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.data.lens = lens * (0.62 if VERT else 1.0); c.data.clip_end = 3000; S.camera = c
    bpy.ops.object.empty_add(location=look); t = bpy.context.object
    con = c.constraints.new('TRACK_TO'); con.target = t; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'
    return c, t


def cam_move(c, t, frames_locs, frames_looks=None):
    # linear: the camera never eases to a stop inside a shot (qa: the picture must keep moving)
    key(c, 'location', frames_locs, 'LINEAR')
    if frames_looks: key(t, 'location', frames_looks, 'LINEAR')


def ground(col='#e9c46a', size=600, z=0.0):
    o = add('plane', col, size=size, location=(0, 0, z)); return o


def person(x, y, z=0.0, s=1.0, shirt='#e76f51'):
    """tiny capsule worker with a hard hat (s=1 -> 1.8 units tall: for close-ups use the unit as 1 m)"""
    parts = [cyl(x, y, z + 0.0, 0.16 * s, 0.85 * s, '#264653', 10), cyl(x, y, z + 0.85 * s, 0.24 * s, 0.6 * s, shirt, 12)]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16 * s, location=(x, y, z + 1.6 * s)); hd = bpy.context.object; hd.data.materials.append(mat('#f4c095')); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.18 * s, location=(x, y, z + 1.68 * s)); hat = bpy.context.object; hat.scale = (1, 1, 0.55); hat.data.materials.append(mat('#ffbe0b')); bpy.ops.object.shade_smooth()
    bpy.ops.object.empty_add(location=(x, y, z)); root = bpy.context.object
    for p in parts + [hd, hat]:
        p.parent = root; p.matrix_parent_inverse = root.matrix_world.inverted()
    return root


GLASS, GLASS2, CORE, STEEL, CONC = '#9fc5e8', '#7aa6cf', '#d9e2ec', '#adb5bd', '#c9c2b8'
WING_ANG = [math.pi / 2, math.pi / 2 + 2 * math.pi / 3, math.pi / 2 + 4 * math.pi / 3]
NT, TH = 26, 2.25   # tiers and tier height (units of 10 m): 26 x 22.5 m = 585 m of concrete


def tier_parts(i, x, y, col=GLASS, tip=True):
    """one tier of the Y plan: hex core + three wings; the wing whose turn it is steps back (spiral setbacks)"""
    objs = []; z = i * TH
    rc = 2.3 - 0.9 * i / NT
    objs.append(cyl(x, y, z, rc, TH, CORE if col == GLASS else col, 6))
    for k, a in enumerate(WING_ANG):
        steps = sum(1 for j in range(i + 1) if j % 3 == k)
        L = max(0.4, 7.2 - 0.82 * steps); w = 2.5 - 0.6 * i / NT
        if L > 0.5:
            cx, cy = x + math.cos(a) * L / 2, y + math.sin(a) * L / 2
            b = box(cx, cy, z, L, w, TH * 0.96, col if (i % 2 == 0 or col != GLASS) else GLASS2, rot=a); objs.append(b)
            if tip: objs.append(cyl(x + math.cos(a) * L, y + math.sin(a) * L, z, w / 2, TH * 0.96, col if (i % 2 == 0 or col != GLASS) else GLASS2, 16))
    return objs


def join(objs, name='j'):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); o = bpy.context.object; o.name = name
    return o


def tower(x=0.0, y=0.0, tiers=NT, col=GLASS, spire=1.0, grow=None, spire_grow=None):
    """the whole tower; grow=(f0, f1) builds it tier by tier between those frames; spire 0..1 = how far the spire is out"""
    ts = []
    for i in range(tiers):
        o = join(tier_parts(i, x, y, col), 'tier%d' % i)
        bpy.ops.object.origin_set(type='ORIGIN_CURSOR') if False else None
        ts.append(o)
        if grow:
            f0, f1 = grow; fi = f0 + (f1 - f0) * i / tiers
            o.location.z = 0; base_z = i * TH
            # each tier pops up from the tier below: scale around its own bottom
            bpy.context.scene.cursor.location = (x, y, base_z); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
            bpy.context.view_layer.objects.active = o; bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
            key(o, 'scale', [(1, (1, 1, 0.001)), (max(1, int(fi)), (1, 1, 0.001)), (int(fi) + 4, (1, 1, 1))])
    sp = None
    if spire is not None:
        top = tiers * TH
        sp = cyl(x, y, top - 20.0 * (1 - spire), 1.2, 24.3, STEEL, 12, r2=0.08)
        if spire_grow:
            key(sp, 'location', [(f, (x, y, top - 24.0 * (1 - v))) for f, v in spire_grow], 'CONSTANT' if len(spire_grow) > 4 else 'LINEAR')
    return ts, sp


def section_ground(x0=-12, x1=12, depth=6.0, yfront=-1.0, yback=20, water=True):
    """cutaway of the ground: sand on top, soft crumbly rock below, salty water soaked in (front face at y=yfront)"""
    w = x1 - x0; cx = (x0 + x1) / 2
    box(0, yfront + 400, -0.02, 1200, 800, 0.02, '#e9c46a')   # the desert floor behind the cut
    box(cx, (yfront + yback) / 2, -0.8, w, yback - yfront, 0.8, '#e9c46a')
    box(cx, (yfront + yback) / 2, -depth, w, yback - yfront, depth - 0.8, '#b08968')
    if water: box(cx, (yfront + yback) / 2 - 0.01, -depth + 0.01, w + 0.02, yback - yfront + 0.01, depth * 0.55, '#5fa8d3', alpha=0.55)
    for j in range(40):   # pebbles of crumbly stone on the cut face
        r = random.uniform(0.08, 0.25)
        add('ico_sphere', '#9c6644', radius=r, subdivisions=1, location=(random.uniform(x0 + .3, x1 - .3), yfront - 0.02, random.uniform(-depth + .3, -1.0)))


def sun_disc(x, y, z, r=6, col='#ffd166'):
    o = add('uv_sphere', col, radius=r, location=(x, y, z)); return o


def emit_note(): pass

C = None
# ------------------------------------------------------------------------------------------------------------------ shots
if shot == 'hook':      # cutaway: tower base on soft ground, rows of piles underneath, camera rising from the piles to the sky
    section_ground(-70, 70, 30.0)
    box(0, 4, -0.37, 16, 14, 0.37, CONC)   # the raft (3.7 m)
    for i in range(-6, 7):
        for j in range(0, 3):
            if j == 0: cyl(i * 1.1, -1.0, -4.67, 0.15, 4.3, '#8d99ae', 12)
    tower(0, 6)
    c, t = camera((10, -26, -4), (0, 4, -3), 30)
    cam_move(c, t, [(1, (10, -26, -4)), (NF, (14, -40, 16))], [(1, (0, 4, -3)), (NF, (0, 6, 20))])

elif shot == 'telescope':   # the spire slides out of the top of the tower
    ts, sp = tower(0, 0, spire=0.15, spire_grow=[(1, 0.15), (NF - 10, 1.0)])
    if VERT:   # vertical: closer, the spire fills the frame
        c, t = camera((16, -24, 46), (0, 0, 52), 36)
        cam_move(c, t, [(1, (17, -25, 44)), (NF, (12, -18, 58))], [(1, (0, 0, 51)), (NF, (0, 0, 64))])
    else:
        c, t = camera((24, -34, 54), (0, 0, 56), 36)
        cam_move(c, t, [(1, (20, -28, 48)), (NF, (14, -22, 70))], [(1, (0, 0, 52)), (NF, (0, 0, 72))])

elif shot == 'skyline':     # the tower next to two stacked lattice towers of 330 m (Eiffel-height comparison)
    ground('#e9c46a'); tower(0, 0)
    for k in range(2):
        z0 = k * 33.0
        cyl(-16, 0, z0, 6.0, 30.0, '#b5838d', 4, r2=0.7); cyl(-16, 0, z0 + 30, 0.7, 3.0, '#b5838d', 4, r2=0.1)
    box(16, 0, 0, 6, 6, 3.5, '#e5989b')
    c, t = camera((5, -95, 8), (0, 0, 30), 30)
    cam_move(c, t, [(1, (5, -95, 6)), (NF, (-6, -110, 30))], [(1, (-4, 0, 22)), (NF, (-4, 0, 44))])

elif shot == 'heat':        # desert, big sun, a thermometer climbing past 50
    ground('#f4a261')
    sd_ = sun_disc(10, 60, 22, 7, '#ffd166'); key(sd_, 'scale', [(f, ((1 + 0.12 * math.sin(f / 4.0)),) * 3) for f in range(1, NF + 1, 4)])
    for i in range(12): add('cone', '#e9c46a', radius1=2 + i % 3, radius2=0, depth=1.5 + (i % 4) * 0.6, location=(-20 + i * 4, 30 + (i % 3) * 6, 0.6))
    cyl(0, 0, 0, 0.55, 9.0, '#ffffff', 24, alpha=1.0); bulb = add('uv_sphere', '#e63946', radius=1.0, location=(0, 0, 0.4))
    liq = cyl(0, -0.05, 0.5, 0.35, 1.0, '#e63946', 16); key(liq, 'scale', [(1, (1, 1, 1.5)), (NF - 5, (1, 1, 8.2))], 'LINEAR')
    sn_ = bpy.data.objects[0] if False else None
    for i in range(10): box(0.62, 0, 1 + i * 0.8, 0.4, 0.15, 0.06, '#1b1712')
    c, t = camera((3, -16, 5), (0, 0, 5), 32)
    cam_move(c, t, [(1, (3, -16, 3.5)), (NF, (2, -13, 6.5))], [(1, (0, 0, 3)), (NF, (0, 0, 6.5))])

elif shot == 'lot':         # empty patch of sand (1 unit = 1 m), an excavator scooping, dust
    ground('#e9c46a')
    for i in range(25): add('ico_sphere', '#d4a373', radius=random.uniform(0.2, 0.6), subdivisions=1, location=(random.uniform(-12, 12), random.uniform(-4, 20), 0.05))
    ex = []
    ex.append(box(0, 0, 0.0, 3.2, 2.4, 0.9, '#343a40'))
    ex.append(box(0, 0, 0.9, 2.8, 2.2, 1.1, '#ffbe0b')); ex.append(box(-0.8, 0, 2.0, 1.2, 1.6, 1.1, '#ffbe0b')); ex.append(box(-0.8, -0.82, 2.3, 1.0, 0.04, 0.6, '#5fa8d3'))
    bpy.ops.object.empty_add(location=(0.9, 0, 1.8)); arm_root = bpy.context.object
    a1 = box(1.7, 0, 1.6, 3.6, 0.45, 0.45, '#ffbe0b'); a2 = box(3.6, 0, 0.0, 0.45, 0.45, 2.4, '#ffbe0b'); bk = box(3.6, 0, -0.3, 0.9, 0.9, 0.6, '#495057')
    for o in (a1, a2, bk): o.parent = arm_root; o.matrix_parent_inverse = arm_root.matrix_world.inverted()
    key(arm_root, 'rotation_euler', [(1, (0, 0.35, 0)), (35, (0, -0.25, 0)), (60, (0, 0.35, 0)), (NF, (0, -0.25, 0))])
    for i in range(8):
        d = add('ico_sphere', '#d4a373', radius=0.3, subdivisions=1, location=(4.2, 0, 0.3))
        f0 = 30 + i * 3
        key(d, 'location', [(1, (4.2, 0, -2)), (f0, (4.2, 0, 0.3)), (f0 + 20, (4.2 + random.uniform(-1, 1), random.uniform(-1.5, 1.5), 2.5 + random.uniform(0, 1.5)))])
    person(-4, 2, 0, 1.0)
    c, t = camera((9, -14, 6), (1, 2, 1), 28)
    cam_move(c, t, [(1, (10, -14, 6)), (NF, (6, -11, 4))])

elif shot == 'soft':        # cutaway close: sand, crumbly rock, salty water rising through it
    section_ground(-8, 8, 6.0, water=False)
    wtr = box(0, 9.5, -6.0, 16.05, 21.05, 0.1, '#5fa8d3', alpha=0.6)
    key(wtr, 'scale', [(1, (16.05, 21.05, 0.5)), (NF - 10, (16.05, 21.05, 4.2))])
    for j in range(12):
        b = add('uv_sphere', '#caf0f8', radius=0.12, location=(random.uniform(-7, 7), -1.1, -5.5))
        f0 = random.randint(1, 40); key(b, 'location', [(f0, (b.location.x, -1.1, -5.5)), (f0 + 45, (b.location.x + random.uniform(-.5, .5), -1.1, -1.5))], 'LINEAR')
    c, t = camera((2, -16, -2.5), (0, 0, -3), 30)
    cam_move(c, t, [(1, (3, -17, -2.0)), (NF, (-1, -14, -3.2))])

elif shot == 'sandcastle':  # a sandcastle (1 unit = 10 cm) slumps and collapses
    ground('#e9c46a')
    parts = [cyl(0, 0, 0, 2.0, 1.6, '#d4a373', 20), cyl(0, 0, 1.6, 1.4, 1.4, '#d4a373', 20)]
    for a in range(4):
        ang = a * math.pi / 2 + 0.4; parts.append(cyl(math.cos(ang) * 1.7, math.sin(ang) * 1.7, 1.6, 0.45, 1.6, '#c8965f', 12))
    flag = box(0, 0, 3.0, 0.06, 0.06, 1.4, '#6c584c'); parts.append(flag); fl = box(0.35, 0, 3.9, 0.7, 0.04, 0.45, '#e63946'); parts.append(fl)
    for k, p in enumerate(parts):
        a_ = int(NF * 0.12 + k * NF * 0.09); b_ = a_ + int(NF * 0.14)
        key(p, 'location', [(1, tuple(p.location)), (a_, tuple(p.location)), (b_, (p.location.x * 1.25, p.location.y * 1.25, 0.1))])
        key(p, 'rotation_euler', [(a_, (0, 0, 0)), (b_, (random.uniform(-1.2, 1.2), random.uniform(-1.2, 1.2), 0))])
    c, t = camera((6, -9, 4), (0, 0, 1.5), 32)
    cam_move(c, t, [(1, (6, -9, 4)), (NF, (5, -8, 3))])

elif shot == 'drill':       # cutaway: a drilling rig screws a 1.5 m hole 43 m down (1 unit = 10 m)
    section_ground(-10, 10, 6.0)
    box(0, 0.6, 0, 2.0, 1.2, 0.6, '#ffbe0b'); mast = box(0, 0.4, 0.6, 0.3, 0.3, 4.5, '#e76f51')
    aug = cyl(0, 0.0, 0, 0.075, 4.6, '#6c757d', 12)
    key(aug, 'location', [(1, (0, 0, 0.3)), (NF - 5, (0, 0, -4.4))], 'LINEAR')
    key(aug, 'rotation_euler', [(1, (0, 0, 0)), (NF, (0, 0, 40))], 'LINEAR')
    hole = cyl(0, -0.99, 0, 0.09, 0.01, '#3d2b1f', 16)
    key(hole, 'location', [(1, (0, -0.99, 0)), (NF - 5, (0, -0.99, -4.3))], 'LINEAR'); key(hole, 'scale', [(1, (1, 1, 0.01)), (NF - 5, (1, 1, 4.3))], 'LINEAR')
    c, t = camera((5, -14, -0.5), (0, 0, -1.5), 30)
    cam_move(c, t, [(1, (5, -14, 1)), (NF, (3, -11, -3.2))], [(1, (0, 0, 0)), (NF, (0, 0, -3.5))])

elif shot == 'pilefill':    # a steel cage drops into the hole, concrete rises around it (1 unit = 1 m, 43 m pile shown short)
    section_ground(-6, 6, 8.0, yfront=-1.0, water=False)
    holew = box(0, -0.2, -8.0, 1.6, 1.6, 8.0, '#3d2b1f')
    cage = []
    for k in range(8):
        a = k * math.pi / 4; cage.append(cyl(math.cos(a) * 0.55, -0.2 + math.sin(a) * 0.55, 0, 0.05, 8.0, '#495057', 6))
    for k in range(8): bpy.ops.mesh.primitive_torus_add(major_radius=0.56, minor_radius=0.04, location=(0, -0.2, k)); r = bpy.context.object; r.data.materials.append(mat('#495057')); cage.append(r)
    cg = join(cage, 'cage'); key(cg, 'location', [(1, (0, 0, 9.5)), (45, (0, 0, -7.9))])
    conc = box(0, -0.2, -8.0, 1.5, 1.5, 0.01, '#adb5bd'); key(conc, 'scale', [(45, (1.5, 1.5, 0.01)), (NF, (1.5, 1.5, 8.0))])
    c, t = camera((4, -12, 0), (0, 0, -3.5), 28)
    cam_move(c, t, [(1, (4, -12, 1.5)), (NF, (3, -10, -1.5))])

elif shot == 'piles':       # aerial: almost 200 piles appear in waves under the future tower
    ground('#e9c46a')
    pts = []
    for i in range(-9, 10):
        for j in range(-9, 10):
            x, y = i * 0.75, j * 0.75
            r = math.hypot(x, y); ang = math.atan2(y, x)
            inY = r < 2.6 or any(abs(math.sin(ang - a)) * r < 1.3 and math.cos(ang - a) > 0 and r < 7.3 for a in WING_ANG)
            if inY: pts.append((x, y))
    for k, (x, y) in enumerate(pts):
        p = cyl(x, y, -0.6, 0.075, 0.6, '#8d99ae', 10); f0 = 5 + int((NF - 15) * math.hypot(x, y) / 8.5)
        key(p, 'location', [(1, (x, y, -0.65)), (f0, (x, y, -0.65)), (f0 + 6, (x, y, 0.0))])
    if VERT:
        c, t = camera((5, -8, 10), (0, -1.5, -2.5), 30)
        cam_move(c, t, [(1, (6, -9, 11)), (NF, (4, -7, 8))])
    else:
        c, t = camera((10, -14, 16), (0, 0, 0), 30)
        cam_move(c, t, [(1, (9, -11, 7)), (NF, (-7, -10, 5))], [(1, (0, 0, 0)), (NF, (0, 1.5, 0))])
    print('piles', len(pts))

elif shot == 'grip':        # one pile in the ground, arrows press on it from every side (friction)
    section_ground(-5, 5, 9.0, water=False)
    cyl(0, -0.4, -8.5, 0.75, 8.5, '#8d99ae', 20)
    for k in range(7):
        z = -1.4 - k * 1.0
        for sgn in (-1, 1):
            bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.25, radius2=0, depth=0.7, location=(sgn * 2.0, -1.1, z), rotation=(0, -sgn * math.pi / 2, 0))
            a = bpy.context.object; a.data.materials.append(mat('#e63946'))
            key(a, 'location', [(1 + k * 4, (sgn * 2.6, -1.1, z)), (20 + k * 4, (sgn * 1.15, -1.1, z)), (40 + k * 4, (sgn * 1.4, -1.1, z)), (60 + k * 4, (sgn * 1.15, -1.1, z))])
    c, t = camera((3, -13, -3.5), (0, 0, -4.5), 32)
    cam_move(c, t, [(1, (3, -13, -2.5)), (NF, (1, -11, -5.5))])

elif shot == 'raft':        # the 3.7 m raft is poured over the piles in four parts
    ground('#e9c46a')
    for i in range(-8, 9):
        for j in range(-8, 9):
            if math.hypot(i, j) < 8.5: cyl(i * 0.8, j * 0.8, -0.2, 0.075, 0.25, '#8d99ae', 8)
    cols = ['#adb5bd', '#ced4da', '#b8bdc2', '#9aa1a8']
    for k, a in enumerate(WING_ANG):
        L = 7.6; o = box(math.cos(a) * L / 2, math.sin(a) * L / 2, 0, L, 3.4, 0.37, cols[k], rot=a)
        f0 = 8 + k * 20; key(o, 'scale', [(1, (L, 3.4, 0.001)), (f0, (L, 3.4, 0.001)), (f0 + 18, (L, 3.4, 0.37))])
    cc = cyl(0, 0, 0, 2.8, 0.37, cols[3], 6); key(cc, 'scale', [(1, (1, 1, 0.001)), (68, (1, 1, 0.001)), (NF - 2, (1, 1, 1))])
    c, t = camera((9, -12, 9), (0, 0, 0), 32)
    cam_move(c, t, [(1, (10, -13, 10)), (NF, (7, -11, 7))])

elif shot == 'salt':        # salty water around the foundation, rust spots appear, a blue protective grid switches on
    section_ground(-9, 9, 5.0, water=True)
    box(0, 4, -0.37, 14, 12, 0.37, CONC)
    spots = []
    for k in range(14):
        s_ = add('ico_sphere', '#bc4749', radius=0.18, subdivisions=2, location=(random.uniform(-6, 6), -1.05, random.uniform(-0.35, -0.05)))
        a_ = int(5 + k * NF * 0.035); b_ = int(NF * 0.6 + k * NF * 0.02); key(s_, 'scale', [(1, (0.01, 0.01, 0.01)), (a_, (0.01, 0.01, 0.01)), (a_ + 8, (1, 1, 1)), (b_, (1, 1, 1)), (b_ + 10, (0.01, 0.01, 0.01))])
    for k in range(9):
        g = box(-7 + k * 1.75, -1.06, -0.55, 0.06, 0.02, 0.06, '#4cc9f0'); key(g, 'scale', [(1, (0.06, 0.02, 0.06)), (50, (0.06, 0.02, 0.06)), (58, (0.12, 0.03, 0.12))])
    line = box(0, -1.06, -0.55, 0.02, 0.02, 0.06, '#4cc9f0'); key(line, 'scale', [(int(NF * 0.55), (0.02, 0.02, 0.06)), (NF, (14.5, 0.02, 0.06))], 'LINEAR')
    for j in range(18):
        bb = add('uv_sphere', '#caf0f8', radius=0.09, location=(0, -1.08, -3))
        x_ = random.uniform(-6, 6); ph = random.randint(0, 40); pts = []
        for f in range(1 - ph, NF + 41, 40):
            pts += [(max(1, f), (x_, -1.08, -2.6)), (max(1, f + 39), (x_ + 0.3, -1.08, -0.6))]
        key(bb, 'location', pts, 'LINEAR')
    c, t = camera((3, -9, 0.5), (0, 0, -0.6), 30)
    cam_move(c, t, [(1, (4, -9.5, 0.4)), (NF, (-2, -8, -0.4))], [(1, (0, 0, -0.8)), (NF, (0, 0, -1.0))])

elif shot == 'topple':      # a plain thin slab-tower wobbles; it would tip over
    ground('#e9c46a')
    tw = box(0, 0, 0, 3.0, 3.0, 40, '#ced4da')
    key(tw, 'rotation_euler', [(f, (0, (0.04 + 0.12 * f / NF) * math.sin(f / 6.0), 0)) for f in range(1, NF + 1, 3)])
    c, t = camera((40, -70, 18), (0, 0, 18), 30)
    cam_move(c, t, [(1, (40, -70, 18)), (NF, (34, -60, 14))])

elif shot == 'yplan':       # view from above: the Y floor plan grows out of the hexagonal core, then turns
    ground('#e9c46a')
    bpy.ops.object.empty_add(location=(0, 0, 0)); root = bpy.context.object
    core = cyl(0, 0, 0, 2.3, 0.6, CORE, 6); core.parent = root
    for k, a in enumerate(WING_ANG):
        w = box(0, 0, 0, 7.2, 2.5, 0.55, GLASS, rot=a); w.parent = root
        bpy.context.scene.cursor.location = (0, 0, 0)
        w.location = (0, 0, 0)
        key(w, 'location', [(1, (0, 0, 0)), (10 + k * 8, (0, 0, 0)), (28 + k * 8, (math.cos(a) * 3.6, math.sin(a) * 3.6, 0))])
        key(w, 'scale', [(1, (0.01, 2.5, 0.55)), (10 + k * 8, (0.01, 2.5, 0.55)), (28 + k * 8, (7.2, 2.5, 0.55))])
        tp = cyl(math.cos(a) * 7.2, math.sin(a) * 7.2, 0, 1.25, 0.55, GLASS, 20); tp.parent = root
        key(tp, 'scale', [(1, (0.01, 0.01, 0.01)), (28 + k * 8, (0.01, 0.01, 0.01)), (33 + k * 8, (1, 1, 1))])
    key(root, 'rotation_euler', [(1, (0, 0, 0)), (NF, (0, 0, 0.02 * NF))], 'LINEAR')
    c, t = camera((0.01, -1.5, 30), (0, 0, 0), 35)
    cam_move(c, t, [(1, (0.01, -1.5, 30)), (NF, (0.01, -3, 26))])

elif shot == 'tripod':      # low angle: three wings hold the core like the legs of a tripod; arrows push, nothing tips
    ground('#e9c46a')
    for i in range(10): tp = join(tier_parts(i, 0, 0), 't%d' % i)
    for k, a in enumerate(WING_ANG):
        bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.9, radius2=0, depth=2.4, location=(math.cos(a) * 13, math.sin(a) * 13, 12), rotation=(0, math.pi / 2, a + math.pi))
        ar = bpy.context.object; ar.data.materials.append(mat('#e63946'))
        key(ar, 'location', [(1 + k * 15, (math.cos(a) * 14, math.sin(a) * 14, 12)), (20 + k * 15, (math.cos(a) * 9.5, math.sin(a) * 9.5, 12)), (35 + k * 15, (math.cos(a) * 11, math.sin(a) * 11, 12))])
    c, t = camera((28, -30, 6), (0, 0, 9), 28)
    cam_move(c, t, [(1, (30, -30, 5)), (NF, (36, -18, 8))])

elif shot in ('vortex', 'confuse'):   # wind particles flow past; behind a plain block they roll into alternating whirlpools
    ground('#e9c46a')
    if shot == 'vortex':
        tw = box(0, 0, 0, 4, 4, 30, '#ced4da')
        key(tw, 'rotation_euler', [(f, (0.07 * math.sin(f / 7.0), 0, 0)) for f in range(1, NF + 1, 3)])
    else:
        for i in range(NT): join(tier_parts(i, 0, 0), 't%d' % i)
    rnd = random.Random(3)
    for k in range(110):
        z = rnd.uniform(2, 50 if shot == 'confuse' else 28); y0 = rnd.uniform(-2.5, 2.5); f0 = rnd.randint(-40, max(30, NF - 30))
        b = add('uv_sphere', '#ffffff', radius=1.0, location=(-30, y0, z), segments=10, ring_count=6)
        pts = []
        for f in range(1, NF + 1, 6):
            tt = (f - f0) / 70.0; x = -30 + 60 * tt
            if x > 3:
                side = 1 if (int((x - 3) / 6) % 2 == 0) else -1
                yy = y0 + (side * 3.2 * math.sin((x - 3) / 6 * math.pi) if shot == 'vortex' else rnd.uniform(-3, 3) * min(1, (x - 3) / 8))
            else:
                yy = y0 + (math.copysign(max(0, 4 - abs(x)), y0 if y0 else 1) if abs(x) < 4 else 0)
            pts.append((f, (x, yy, z)))
        key(b, 'location', pts, 'LINEAR')
    c, t = camera((20, -48, 30), (4, 0, 16), 30)
    cam_move(c, t, [(1, (18, -50, 32)), (NF, (24, -44, 28))])

elif shot == 'tunnel':      # a small white model in a wind tunnel, streamlines rushing past (1 unit = 10 cm)
    box(0, 0, -0.5, 30, 12, 0.5, '#6c757d'); box(0, 6, 0, 30, 0.4, 8, '#495057'); box(0, 0, 0, 8, 8, 0.15, '#adb5bd')
    for i in range(10): join(tier_parts(i, 0, 1.0, '#f8f9fa'), 'm%d' % i)
    for k in range(26):
        y0, z0 = random.uniform(-3, 4), random.uniform(0.5, 21)
        sl = box(-14, y0, z0, 3.0, 0.08, 0.08, '#4cc9f0'); f0 = random.randint(-30, 40)
        key(sl, 'location', [(1, (-16 + (1 - f0) * 0.4, y0, z0)), (NF, (-16 + (NF - f0) * 0.4, y0, z0))], 'LINEAR')
    for i in range(4): person(-10 + i * 0.0, -4.5, 0.15, 0.0)
    c, t = camera((16, -38, 12), (0, 1, 9), 30)
    cam_move(c, t, [(1, (18, -40, 13)), (NF, (12, -34, 10))])

elif shot == 'growtall':    # the tower grows from ~500 m to its full height
    ground('#e9c46a')
    ts, sp = tower(0, 0, grow=(1, 55), spire=1.0, spire_grow=[(1, 0.0), (55, 0.0), (NF - 5, 1.0)])
    if VERT:
        c, t = camera((12, -30, 4), (0, 0, 30), 30)
        cam_move(c, t, [(1, (12, -30, 3)), (NF, (16, -40, 12))], [(1, (0, 0, 26)), (NF, (0, 0, 42))])
    else:
        c, t = camera((30, -80, 15), (0, 0, 30), 30)
        cam_move(c, t, [(1, (28, -70, 10)), (NF, (30, -92, 34))], [(1, (0, 0, 18)), (NF, (0, 0, 42))])

elif shot == 'orbit':       # the finished tower, slow orbit (used behind the subscribe gag and the ending)
    ground('#e9c46a')
    for k in range(30):
        h = random.uniform(2, 9); box(random.choice([-1, 1]) * random.uniform(12, 40), random.uniform(-40, 40), 0, random.uniform(3, 6), random.uniform(3, 6), h, random.choice(['#ced4da', '#e5989b', '#b5838d', '#ffcdb2']))
    tower(0, 0)
    c, t = camera((60, -80, 25), (0, 0, 40), 30)
    pts = []
    for f in range(1, NF + 1, 10):
        a = -0.9 + 0.012 * f; pts.append((f, (100 * math.cos(a), 100 * math.sin(a), 20 + 8 * f / NF)))
    key(c, 'location', pts, 'LINEAR')

elif shot == 'cube':        # all 330,000 m3 of concrete as one cube (~69 m) next to the tower base and small houses
    ground('#e9c46a'); ts, _ = tower(0, 0, tiers=6, spire=None)
    cu = box(-22, -4, 0, 6.9, 6.9, 6.9, CONC); key(cu, 'scale', [(1, (6.9, 6.9, 0.01)), (50, (6.9, 6.9, 6.9))])
    for i in range(5): box(-30 + i * 1.6, -14, 0, 1.0, 1.0, 0.7, '#e5989b'); add('cone', '#bc4749', radius1=0.75, radius2=0, depth=0.5, location=(-30 + i * 1.6, -14, 0.95), vertices=4)
    c, t = camera((-10, -45, 8), (-16, 0, 6), 30)
    cam_move(c, t, [(1, (-8, -42, 6)), (NF, (-14, -52, 12))])

elif shot == 'rebar':       # bundles of steel bars drop and stack (1 unit = 1 m)
    ground('#ced4da')
    for k in range(5):
        for j in range(9):
            b = cyl(0, 0, 0, 0.08, 9.0, '#6c757d', 8); b.rotation_euler = (0, math.pi / 2, 0)
            y, z = -1.2 + j * 0.3, 0.1 + k * 0.32
            key(b, 'location', [(1, (-4.5, y, z + 12)), (10 + k * 14, (-4.5, y, z + 12)), (22 + k * 14, (-4.5, y, z))])
    person(4.5, -2.5, 0, 1.0); person(5.5, 1.5, 0, 1.0, '#2a9d8f')
    c, t = camera((5, -10, 4), (0, 0, 0.8), 30)
    cam_move(c, t, [(1, (6, -10, 4)), (NF, (3, -8, 3))])

elif shot == 'ice':         # a mixer drum turns, flakes of ice tumble in (1 unit = 1 m)
    ground('#e9c46a')
    box(-1, 0, 0, 7, 2.4, 1.2, '#ffbe0b'); box(-3.8, 0, 1.2, 1.6, 2.3, 1.8, '#ffbe0b')
    for wx in (-3.5, -0.5, 1.5):
        for wy in (-1.2, 1.2): w = add('cylinder', '#22223b', radius=0.55, depth=0.4, location=(wx, wy, 0.55), rotation=(math.pi / 2, 0, 0))
    bpy.ops.object.empty_add(location=(0.4, 0, 2.6)); dr = bpy.context.object; dr.rotation_euler = (0, -0.25, 0)
    drum = add('cylinder', '#e76f51', radius=1.3, depth=4.5, location=(0, 0, 0), rotation=(0, math.pi / 2, 0), vertices=10); drum.parent = dr
    for k in range(5):
        st = box(-2 + k, 0, -0.06, 0.2, 2.7, 0.2, '#f4a261'); st.rotation_euler = (0, 0, 0); st.location = (-2 + k, 0, 1.2); st.parent = dr
    key(dr, 'rotation_euler', [(1, (0.0, -0.25, 0)), (NF, (0.12 * NF, -0.25, 0))], 'LINEAR')
    for k in range(30):
        ic = add('cube', '#caf0f8', size=0.3, location=(3.2, 0, 7))
        f0 = (k * max(70, NF - 20)) // 30 + 1; x = random.uniform(2.6, 3.4); y = random.uniform(-0.4, 0.4)
        key(ic, 'location', [(1, (x, y, 9)), (f0, (x, y, 9)), (f0 + 18, (2.6, y * 0.5, 3.2))], 'LINEAR')
        key(ic, 'rotation_euler', [(f0, (0, 0, 0)), (f0 + 18, (random.uniform(0, 6), random.uniform(0, 6), 0))], 'LINEAR')
    if VERT:   # vertical: the truck sits in the top band, above the captions
        c, t = camera((7, -8, 3.5), (1, 0, -1.0), 30)
        cam_move(c, t, [(1, (7.5, -8.5, 3.5)), (NF, (6, -7, 3))])
    else:
        c, t = camera((10, -11, 5), (1, 0, 2.5), 30)
        cam_move(c, t, [(1, (11, -11, 5)), (NF, (8, -9, 4))])

elif shot == 'night':       # half-built tower at night: work lights on the top floors (the background is drawn dark)
    ground('#3d405b')
    ts, _ = tower(0, 0, tiers=16, col='#8d99ae', spire=None)
    for k in range(10):
        l = add('uv_sphere', '#ffd166', radius=0.5, location=(random.uniform(-5, 5), random.uniform(-5, 5), 16 * TH + 0.3))
        key(l, 'scale', [(f, ((1.8 if ((f // 6 + k) % 3) else 0.05),) * 3) for f in range(1, NF + 1, 6)], 'CONSTANT')
    c, t = camera((30, -60, 20), (0, 0, 24), 30)
    cam_move(c, t, [(1, (32, -62, 18)), (NF, (24, -54, 30))])

elif shot in ('pump', 'pumpup'):   # ground pumps push a blob of concrete up the pipe along the tower to ~600 m
    ground('#e9c46a')
    ts, _ = tower(0, 0, tiers=26, spire=None)
    for k in range(3): box(-14 + k * 2.0, -12, 0, 1.6, 0.8, 0.8, '#ffbe0b')
    pipe = []
    pipe.append(box(-12, -10, 0.4, 0.25, 10, 0.25, '#495057', base=True)); pipe[-1].location = (-12, -10 + 5, 0.4); pipe[-1].scale = (0.25, 10.0, 0.25)
    vp = box(-6.5, -6, 0, 0.3, 0.3, 58.5, '#495057')
    hp = box(-9.25, -6, 0.3, 5.5, 0.3, 0.3, '#495057')
    blob = add('uv_sphere', '#e63946', radius=0.55, location=(-12, -12, 0.6))
    key(blob, 'location', [(1, (-12, -12, 0.6)), (12, (-6.5, -6, 0.6)), (NF - 5, (-6.5, -6, 58.0))], 'LINEAR')
    if shot == 'pump':
        c, t = camera((10, -40, 6), (-7, -6, 4), 30)
        cam_move(c, t, [(1, (8, -38, 4)), (NF, (10, -44, 14))], [(1, (-8, -6, 2)), (NF, (-6, -6, 14))])
    else:
        c, t = camera((10, -40, 6), (-6.5, -6, 6), 32)
        cam_move(c, t, [(1, (10, -38, 2)), (NF, (14, -40, 58))], [(1, (-6.5, -6, 2)), (NF, (-6.5, -6, 58))])

elif shot == 'backup':      # a spare pump parked high up in the tower; dust settles on it (cutaway of one floor)
    box(0, 0, 0, 14, 10, 0.3, CONC); box(0, 5, 0.3, 14, 0.3, 4, CORE); box(-7, 0, 0.3, 0.3, 10, 4, CORE)
    box(0, 1, 0.3, 3.2, 1.6, 1.4, '#ffbe0b'); cyl(2.0, 1, 0.3, 0.2, 4.0, '#495057', 10)
    for k in range(40):
        d = add('ico_sphere', '#d6ccc2', radius=0.05, subdivisions=1, location=(random.uniform(-1.5, 1.5), random.uniform(0.3, 1.7), 4))
        f0 = random.randint(1, 50); key(d, 'location', [(1, (d.location.x, d.location.y, 4.5)), (f0, (d.location.x, d.location.y, 4.5)), (f0 + 40, (d.location.x, d.location.y, 1.72))], 'LINEAR')
    for k in range(6): add('uv_sphere', '#ffffff', radius=0.6, location=(-9 - k * 2, -8 + k, 2 + k * 0.5))
    c, t = camera((7, -9, 4), (0, 1, 1.2), 28)
    cam_move(c, t, [(1, (8, -9, 4.5)), (NF, (5, -7, 3))])

elif shot == 'jumpform':    # core wall: a mould box climbs one floor at a time (1 unit = 1 m)
    box(0, 0, 0, 10, 10, 0.3, CONC)
    walls = []
    for k in range(4):
        w = box(0, 0, 0.3 + k * 3.0, 6, 6, 3.0, '#ced4da'); key(w, 'scale', [(1, (6, 6, 0.001)), (5 + k * 22, (6, 6, 0.001)), (18 + k * 22, (6, 6, 3.0))])
    form = box(0, 0, 0.3, 6.8, 6.8, 3.3, '#e76f51', alpha=1.0)
    key(form, 'location', [(1 + k * 22 if False else 1, (0, 0, 0.3))] + [(f, (0, 0, 0.3 + 3.0 * k2)) for k2 in range(1, 4) for f in (18 + (k2 - 1) * 22, 22 + (k2 - 1) * 22)][1::2] if False else [(1, (0, 0, 0.3)), (18, (0, 0, 0.3)), (24, (0, 0, 3.3)), (40, (0, 0, 3.3)), (46, (0, 0, 6.3)), (62, (0, 0, 6.3)), (68, (0, 0, 9.3))])
    form.scale = (6.8, 6.8, 1.6); key(form, 'scale', [(1, (6.8, 6.8, 1.6))])
    for k in range(4): person(-4 + k * 0.5, -4.2, 0.3 + (1 if k > 1 else 0), 1.0)
    c, t = camera((14, -18, 10), (0, 0, 5), 30)
    cam_move(c, t, [(1, (14, -18, 7)), (NF, (12, -16, 14))], [(1, (0, 0, 3)), (NF, (0, 0, 9))])

elif shot == 'floors':      # floors stacking fast next to a big clock whose hand spins (a floor every three days)
    for k in range(12):
        f = join(tier_parts(0, 0, 0, '#ced4da', tip=True), 'f%d' % k); f.scale = (0.5, 0.5, 0.2); f.location = (0, 0, 0)
        key(f, 'location', [(1, (0, 0, 40)), (4 + k * 7, (0, 0, 40)), (10 + k * 7, (0, 0, k * 0.47))])
    clk = cyl(9, 4, 0, 3.2, 0.4, '#ffffff', 40); clk.location = (9, 3.6, 4); clk.rotation_euler = (math.pi / 2, 0, 0)
    bpy.ops.object.empty_add(location=(9, 3.1, 4)); hr = bpy.context.object
    hand = box(0, 0, 0, 0.25, 0.1, 2.6, '#e63946'); hand.location = (9, 3.1, 4); hand.parent = hr; hand.matrix_parent_inverse = hr.matrix_world.inverted()
    key(hr, 'rotation_euler', [(1, (0, 0, 0)), (NF, (0, 6 * math.pi * 2, 0))], 'LINEAR')
    c, t = camera((4, -24, 7), (4, 0, 3.5), 30)
    cam_move(c, t, [(1, (5, -24, 7)), (NF, (2, -21, 8))])

elif shot == 'workers':     # aerial: the busy site full of tiny workers (1 unit = 1 m)
    ground('#e9c46a'); box(0, 6, 0, 20, 10, 6, '#ced4da'); box(0, 6, 6, 8, 8, 12, '#ced4da')
    rnd = random.Random(11)
    for k in range(70):
        x, y = rnd.uniform(-18, 18), rnd.uniform(-14, 0.5); p = person(x, y, 0, 1.0, rnd.choice(['#e76f51', '#2a9d8f', '#f4a261', '#457b9d', '#e63946']))
        dx, dy = rnd.uniform(-3, 3), rnd.uniform(-2, 2); key(p, 'location', [(1, (x, y, 0)), (NF, (x + dx, y + dy, 0))], 'LINEAR')
    for k in range(3): box(-12 + k * 9, -16, 0, 4, 2, 1.6, '#ffbe0b')
    c, t = camera((18, -34, 22), (0, -4, 0), 30)
    cam_move(c, t, [(1, (20, -34, 22)), (NF, (12, -30, 18))])

elif shot == 'glass':       # glass panels slide up and lock onto the facade, bottom to top (1 unit = 1 m)
    box(0, 0.6, 0, 16, 1.0, 14, '#6c757d')
    for r in range(4):
        for cidx in range(6):
            p = box(-6.25 + cidx * 2.5, -0.05, 0.2 + r * 3.4, 2.3, 0.12, 3.2, GLASS if (r + cidx) % 2 else GLASS2)
            f0 = 4 + (r * 6 + cidx) * 3
            key(p, 'location', [(1, (p.location.x, -3, -4)), (f0, (p.location.x, -3, -4)), (f0 + 10, (p.location.x, -0.05, p.location.z))])
    for cidx in range(7): box(-7.5 + cidx * 2.5, -0.15, 0, 0.15, 0.2, 14, '#ced4da')
    c, t = camera((10, -20, 5), (0, 0, 6), 30)
    cam_move(c, t, [(1, (10, -20, 4)), (NF, (6, -16, 10))])

elif shot == 'panel':       # one hand-cut double glass panel turning in the light, a worker beside it (1 unit = 1 m)
    ground('#ced4da')
    bpy.ops.object.empty_add(location=(0, 0, 1.6)); r = bpy.context.object
    for k, (yy, cc) in enumerate([(-0.04, GLASS), (0.04, GLASS2)]):
        p = box(0, yy, -1.5, 1.4, 0.03, 3.0, cc); p.parent = r; p.matrix_parent_inverse = r.matrix_world.inverted()
    fr = box(0, 0, -1.55, 1.5, 0.12, 0.1, '#adb5bd'); fr.parent = r; fr.matrix_parent_inverse = r.matrix_world.inverted()
    key(r, 'rotation_euler', [(1, (0, 0, -0.8)), (NF, (0, 0, 0.9))])
    person(1.8, 0.6, 0, 1.0)
    c, t = camera((2, -6, 2.2), (0.4, 0, 1.6), 32)
    cam_move(c, t, [(1, (2.2, -6, 2.2)), (NF, (1.5, -5, 2))])

elif shot == 'facade512':   # the glass skin climbs the tower; a ring marks 512 m
    ground('#e9c46a')
    ts, _ = tower(0, 0, tiers=26, col='#adb5bd', spire=None)
    for i, o in enumerate(ts): o.data.materials[0] = mat('#adb5bd')
    gl, _ = tower(0, 0, tiers=23, spire=None, grow=(1, NF - 10))
    for o in gl: o.scale.x, o.scale.y = o.scale.x * 1.02, o.scale.y * 1.02
    bpy.ops.mesh.primitive_torus_add(major_radius=9.5, minor_radius=0.18, location=(0, 0, 51.2)); ring = bpy.context.object; ring.data.materials.append(mat('#e63946'))
    c, t = camera((36, -70, 30), (0, 0, 30), 30)
    cam_move(c, t, [(1, (36, -70, 12)), (NF, (30, -64, 50))], [(1, (0, 0, 10)), (NF, (0, 0, 50))])

elif shot == 'spireinside':  # cutaway of the top: steel spire sections stacked inside the core, then they join
    for i in range(14, NT):   # cutaway: only the back wing and the back half of the core walls stay
        z = i * TH; a = WING_ANG[0]; steps = sum(1 for j in range(i + 1) if j % 3 == 0); L = max(0.6, 7.2 - 0.82 * steps)
        box(math.cos(a) * L / 2, math.sin(a) * L / 2, z, L, 2.5, TH * 0.96, GLASS if i % 2 else GLASS2, rot=a)
        box(0, 1.6, z, 4.2, 0.35, TH * 0.96, CORE); box(-2.0, 0, z, 0.35, 3.2, TH * 0.96, CORE); box(2.0, 0, z, 0.35, 3.2, TH * 0.96, CORE)
        box(0, 0, z, 4.4, 3.6, 0.25, '#ced4da')
    segs = []
    for k in range(8):
        s_ = cyl(0, 0, 0, 0.9 - k * 0.07, 1.5, '#e76f51', 12)
        g_ = (NF - 20) / 8.0; key(s_, 'location', [(1, (9, -2, 44 + k * 1.6)), (int(6 + k * g_), (9, -2, 44 + k * 1.6)), (int(6 + k * g_ + 8), (0, 0, 44 + k * 1.6))])
        segs.append(s_)
    c, t = camera((14, -30, 50), (0, 0, 48), 30)
    cam_move(c, t, [(1, (16, -32, 48)), (NF, (11, -26, 52))], [(1, (0, 0, 46)), (NF, (0, 0, 52))])

elif shot == 'jack8':       # the pinnacle rises in eight jerky lifts
    for i in range(18, NT): join(tier_parts(i, 0, 0), 't%d' % i)
    base = cyl(0, 0, NT * TH, 1.2, 10, STEEL, 12, r2=0.55)
    pin = cyl(0, 0, NT * TH + 2, 0.5, 12, '#ced4da', 12, r2=0.06)
    steps = [(1, NT * TH + 2)]
    g8 = (NF - 10) / 8.0
    for k in range(8): steps += [(int(4 + k * g8), NT * TH + 2 + k * 0.9), (int(4 + k * g8 + g8 * 0.82), NT * TH + 2 + (k + 1) * 0.9)]
    key(pin, 'location', [(f, (0, 0, z)) for f, z in steps], 'LINEAR')
    for k in range(8):
        h = box(0.9, 0, NT * TH + 9.5, 0.4, 0.4, 0.6, '#e63946')
    c, t = camera((16, -28, 64), (0, 0, 64), 32)
    cam_move(c, t, [(1, (12, -22, 54)), (NF, (20, -30, 78))], [(1, (0, 0, 58)), (NF, (0, 0, 74))])

elif shot == 'fireworks':   # opening night: fireworks burst around the finished tower
    ground('#3d405b'); tower(0, 0, col='#7aa6cf')
    rnd = random.Random(5)
    for b in range(10):
        cx, cz, f0 = rnd.uniform(-30, 30), rnd.uniform(30, 75), int(3 + b * (NF - 25) / 10); colr = rnd.choice(['#ffd166', '#ef476f', '#06d6a0', '#4cc9f0'])
        for k in range(16):
            a = k * math.pi / 8; sp = add('uv_sphere', colr, radius=0.7, location=(cx, -10, cz), segments=8, ring_count=5)
            key(sp, 'location', [(1, (cx, -10, cz)), (f0, (cx, -10, cz)), (f0 + 14, (cx + math.cos(a) * 9, -10, cz + math.sin(a) * 9))])
            key(sp, 'scale', [(1, (0.01, 0.01, 0.01)), (f0, (0.01, 0.01, 0.01)), (f0 + 2, (1, 1, 1)), (f0 + 14, (1, 1, 1)), (f0 + 22, (0.01, 0.01, 0.01))])
    c, t = camera((40, -120, 30), (0, 0, 45), 30)
    cam_move(c, t, [(1, (40, -120, 26)), (NF, (30, -112, 36))])

elif shot == 'elevator':    # an elevator car shoots up a glass shaft past the floors (1 unit = 1 m)
    for k in range(30): box(0, 0, k * 4.0, 8, 8, 0.3, CONC if k % 2 else '#ced4da')
    box(-3, 2.5, 0, 0.2, 0.2, 120, '#495057'); box(3, 2.5, 0, 0.2, 0.2, 120, '#495057')
    car = box(0, 2.5, 2, 3.0, 2.4, 3.0, '#ffbe0b'); key(car, 'location', [(1, (0, 2.5, 2)), (NF, (0, 2.5, 100))], 'LINEAR')
    p = person(0, 1.6, 2.3, 0.9); key(p, 'location', [(1, (0, 1.6, 2.3)), (NF, (0, 1.6, 100.3))], 'LINEAR')
    c, t = camera((12, -14, 4), (0, 2, 4), 30)
    cam_move(c, t, [(1, (12, -14, 4)), (NF, (12, -14, 102))], [(1, (0, 2, 4)), (NF, (0, 2, 101))])

elif shot == 'sunset':      # the sun sinks behind the horizon, the camera rides up the tower and the sun comes back
    ground('#bc6c25'); tower(0, 0, col='#d4a373')
    sun_ = sun_disc(-60, 400, 10, 22, '#ffb703')
    key(sun_, 'location', [(1, (-60, 400, 30)), (int(NF * 0.45), (-60, 400, -18)), (NF, (-60, 400, -18))], 'LINEAR')
    c, t = camera((25, -40, 2), (-10, 200, 4), 32)
    h_ = int(NF * 0.45); cam_move(c, t, [(1, (25, -40, 2)), (h_, (14, -24, 5)), (NF, (25, -40, 74))], [(1, (-10, 200, 3)), (h_, (-10, 200, 4)), (NF, (-10, 200, 50))])

elif shot == 'spiral':      # camera climbs close along the tower: the setbacks step back one wing at a time, in a spiral
    ground('#e9c46a'); tower(0, 0)
    c, t = camera((16, -16, 5), (0, 0, 8), 30)
    pts, lks = [], []
    for f in range(1, NF + 1, 6):
        u = f / NF; a = -0.8 + 1.6 * u; pts.append((f, (19 * math.cos(a), 19 * math.sin(a) - 4, 5 + 50 * u))); lks.append((f, (0, 0, 9 + 50 * u)))
    key(c, 'location', pts); key(t, 'location', lks)

elif shot == 'crack':       # a block of fresh concrete under a hot sun: cracks run across it (1 unit = 1 m)
    ground('#f4a261'); sun_disc(8, 40, 14, 5, '#ffd166')
    box(0, 0, 0, 6, 4, 1.2, CONC)
    rnd = random.Random(2)
    for k in range(9):
        x0, y0, a = rnd.uniform(-2.5, 2.5), rnd.uniform(-1.5, 1.5), rnd.uniform(0, math.pi)
        cr_ = box(x0, y0, 1.2, 0.01, 0.07, 0.03, '#3d2b1f', rot=a)
        f0 = 10 + k * 7; key(cr_, 'scale', [(1, (0.01, 0.07, 0.03)), (f0, (0.01, 0.07, 0.03)), (f0 + 10, (rnd.uniform(1.5, 3.2), 0.07, 0.03))])
    c, t = camera((5, -8, 5), (0, 0, 1), 30)
    cam_move(c, t, [(1, (5.5, -8.5, 5.5)), (NF, (3.5, -6.5, 4))])

elif shot == 'fridge':      # night: a fridge door swings open, warm light spills out (1 unit = 1 m)
    box(0, 0, -0.05, 12, 12, 0.05, '#3d405b'); box(0, 3, 0, 12, 0.2, 3.2, '#22223b')
    box(0, 2.3, 0, 1.0, 0.9, 2.0, '#f8f9fa')
    inner = box(0, 1.86, 0.1, 0.86, 0.02, 1.8, '#ffe8a3')
    for k in range(3): box(0, 1.9, 0.5 + k * 0.5, 0.84, 0.06, 0.03, '#ced4da')
    add('uv_sphere', '#e63946', radius=0.1, location=(-0.2, 2.0, 0.65)); add('cube', '#ffbe0b', size=0.2, location=(0.2, 2.0, 1.15))
    bpy.ops.object.empty_add(location=(-0.5, 1.85, 0)); hinge = bpy.context.object
    door = box(0.0, -0.05, 0, 1.0, 0.1, 2.0, '#e9ecef'); door.location = (0, 1.8, 0); door.parent = hinge; door.matrix_parent_inverse = hinge.matrix_world.inverted()
    key(hinge, 'rotation_euler', [(1, (0, 0, 0)), (20, (0, 0, 0)), (40, (0, 0, -1.9))])
    glow = box(0, 0.8, 0.0, 1.4, 2.0, 0.02, '#ffe8a3'); key(glow, 'scale', [(1, (1.4, 2.0, 0.001)), (30, (1.4, 2.0, 0.001)), (42, (1.4, 2.0, 0.02))])
    c, t = camera((2.5, -4.5, 2.2), (0, 1.5, 1.0), 28)
    cam_move(c, t, [(1, (2.8, -5, 2.3)), (NF, (1.8, -3.8, 1.8))])

elif shot == 'crane':       # a tower crane tries to lift a huge steel spire, the boom bends, nope (1 unit = 1 m)
    ground('#e9c46a')
    mast = box(0, 0, 0, 1.2, 1.2, 30, '#ffbe0b')
    bpy.ops.object.empty_add(location=(0, 0, 30)); top = bpy.context.object
    boom = box(9, 0, 29.4, 24, 0.9, 1.2, '#ffbe0b'); boom.parent = top; boom.matrix_parent_inverse = top.matrix_world.inverted()
    cw = box(-4, 0, 28.8, 3, 2, 2, '#495057'); cw.parent = top; cw.matrix_parent_inverse = top.matrix_world.inverted()
    key(top, 'rotation_euler', [(1, (0, 0, 0)), (30, (0, 0, 0)), (60, (0, 0.18, 0)), (70, (0, 0.14, 0)), (NF, (0, 0.2, 0))])
    sp = cyl(19, 0, 0, 2.2, 24, STEEL, 12, r2=0.2); sp.rotation_euler = (0, math.pi / 2, 0); sp.location = (8, 0, 2.2)
    key(sp, 'location', [(1, (8, 0, 2.2)), (35, (8, 0, 3.2)), (60, (8, 0, 2.2))])
    cable = box(19, 0, 4, 0.08, 0.08, 25, '#212529')
    c, t = camera((10, -46, 10), (8, 0, 14), 30)
    cam_move(c, t, [(1, (12, -48, 9)), (NF, (8, -42, 12))])

elif shot == 'cloudtop':    # the top of the tower above a sea of clouds, cool blue air (the background is drawn pale)
    tower(0, 0, col='#9fc5e8')
    rnd = random.Random(9)
    for k in range(90):
        x, y = rnd.uniform(-120, 120), rnd.uniform(-60, 200)
        cl = add('uv_sphere', '#ffffff', radius=rnd.uniform(5, 11), location=(x, y, 38 + rnd.uniform(-2, 2)), segments=16, ring_count=8)
        cl.scale = (1.4, 1.0, 0.45)
        key(cl, 'location', [(1, (x, y, cl.location.z)), (NF, (x + 6, y, cl.location.z))], 'LINEAR')
    c, t = camera((30, -60, 66), (0, 0, 62), 30)
    cam_move(c, t, [(1, (32, -62, 62)), (NF, (24, -52, 72))], [(1, (0, 0, 60)), (NF, (0, 0, 70))])

else:
    raise SystemExit('unknown shot ' + shot)

# keep every shot moving to its last frame: the camera also orbits slowly around the vertical axis (qa: nothing may stand still)
if S.camera is not None and '--nodrift' not in sys.argv:
    bpy.ops.object.empty_add(location=(0, 0, 0)); piv = bpy.context.object
    S.camera.parent = piv
    sgn = 1 if (sum(map(ord, shot)) % 2) else -1
    DR = min(0.3 if shot == 'hook' else 1.0, float(arg('--drift', '0.6')) * NF / 90.0); key(piv, 'rotation_euler', [(1, (0, 0, -DR * sgn)), (NF, (0, 0, DR * sgn))], 'LINEAR')
    key(piv, 'scale', [(f, (1 + 0.07 * math.sin(f / 30.0),) * 3) for f in range(1, NF + 1, 10)])

if '--still' in sys.argv:
    f = int(arg('--still', '1')); S.frame_start = S.frame_end = f
bpy.ops.render.render(animation=True)
print('done', shot, out)
