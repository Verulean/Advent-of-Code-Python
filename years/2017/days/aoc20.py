from collections import defaultdict

from util import ints


fmt_dict = { "cast_type": ints }

Point3D = tuple[int, int, int]

def get_position(p: Point3D, v: Point3D, a: Point3D, t: int) -> Point3D:
    x, y, z = p
    vx, vy, vz = v
    ax, ay, az = a
    n_a = t * (t + 1) // 2
    return (x + t * vx + n_a * ax), (y + t * vy + n_a * ay), (z + t * vz + n_a * az)

def manhattan(p: Point3D) -> int:
    return sum(map(abs, p))

def solve(data: list[list[int]]) -> tuple[int, int]:
    particles = [
        (
            (x, y, z),
            (vx, vy, vz),
            (ax, ay, az)
        )
        for x, y, z, vx, vy, vz, ax, ay, az in data
    ]
    # Part 1
    ans1 = min(range(len(particles)), key=lambda i: manhattan(particles[i][2]))
    # Part 2
    existing_particles = { i: particle for i, particle in enumerate(particles) }
    threshold = 1_000 # how long to wait for a collision
    prev_collision = 0
    collision_map = defaultdict(set)
    t = 0
    while True:
        collided = False
        collision_map.clear()
        for i, particle in existing_particles.items():
            position = get_position(*particle, t)
            collision_map[position].add(i)
        for position, collisions in collision_map.items():
            if len(collisions) > 1:
                collided = True
                for particle in collisions:
                    del existing_particles[particle]
        if collided:
            prev_collision = t
        elif t - prev_collision > threshold:
            break
        t += 1
    return ans1, len(existing_particles)
