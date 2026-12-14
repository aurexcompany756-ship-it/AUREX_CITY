#!/usr/bin/env python3
"""Independent reference tests for the AUREX per-wheel load-transfer equations."""
import math

def longitudinal(mass, height, wheelbase, g):
    return max(0.0, mass) * min(2.0, max(0.1, height)) * min(4.0, max(-4.0, g)) * 9.81 / max(1.0, wheelbase) * 0.5

def lateral(mass, height, track, g):
    return max(0.0, mass) * min(2.0, max(0.1, height)) * min(4.0, max(-4.0, g)) * 9.81 / max(0.8, track) * 0.5

def static_wheel_load(mass, index, front_bias):
    total_weight = max(0.0, mass) * 9.81
    bias = min(0.70, max(0.30, front_bias))
    return total_weight * (bias if index < 2 else 1.0 - bias) * 0.5

def wheel_load(base, index, long_delta, lat_delta):
    front = index < 2
    left = index in (0, 2)
    return max(0.0, max(0.0, base) + (-long_delta if front else long_delta) + (lat_delta if left else -lat_delta))

def main():
    checks = 0
    def check(condition, label):
        nonlocal checks
        assert condition, label
        checks += 1
    m, h, wb, track = 1400.0, 0.56, 2.72, 1.58
    lt = longitudinal(m, h, wb, 1.0)
    lat = lateral(m, h, track, 1.0)
    check(lt > 0 and longitudinal(m,h,wb,-1) < 0, 'acceleration/braking signs')
    check(lat > 0 and lateral(m,h,track,-1) < 0, 'left/right transfer signs')
    check(wheel_load(3500,0,lt,lat) > wheel_load(3500,1,lt,lat), 'positive lateral G loads left side')
    check(wheel_load(3500,2,lt,lat) > wheel_load(3500,0,lt,lat), 'positive longitudinal G loads rear axle')
    check(wheel_load(3500,0,lt,lat) > wheel_load(3500,1,lt,lat), 'positive lateral G unloads right side')
    check(wheel_load(3500,0,-lt,0) > wheel_load(3500,2,-lt,0), 'braking transfers load to front')
    check(wheel_load(100,1,10000,10000) == 0, 'wheel load is never negative')
    check(longitudinal(m,h,wb,9) == longitudinal(m,h,wb,4), 'longitudinal acceleration clamps')
    check(lateral(m,h,track,-9) == lateral(m,h,track,-4), 'lateral acceleration clamps')
    check(longitudinal(-100,h,wb,1) == 0, 'negative mass is rejected')
    check(longitudinal(m,h,0,1) > 0, 'wheelbase has a positive lower bound')
    check(lateral(m,h,0,1) > 0, 'track width has a positive lower bound')
    check(wheel_load(-1,3,0,0) == 0, 'negative suspension load is rejected')
    check(math.isfinite(lt) and math.isfinite(lat), 'normal inputs remain finite')
    check(static_wheel_load(1400,0,0.55) > static_wheel_load(1400,2,0.55), 'front static weight bias is represented')
    check(abs(static_wheel_load(1400,0,0.5)-static_wheel_load(1400,2,0.5)) < 1e-9, 'neutral static weight bias is symmetric')
    check(static_wheel_load(-20,0,0.55) == 0, 'negative mass cannot create static wheel load')
    print(f'{checks}/{checks} load-transfer reference checks passed')

if __name__ == '__main__':
    main()
