import base64
import os
import subprocess
import sys
from functools import lru_cache

required_libraries = ["plotly", "numpy"]

for lib in required_libraries:
    try:
        __import__(lib)
    except ImportError:
        print(f"'{lib}' 라이브러리 설치 중...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", lib])

import plotly.graph_objects as go
import numpy as np


def get_base64_image(file_path):
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            ext = file_path.split('.')[-1].lower()
            mime = "image/png" if ext == "png" else "image/jpeg"
            return f"data:{mime};base64,{encoded}"
    else:
        print(f"경고: '{file_path}' 파일을 찾을 수 없습니다. 파일명을 확인해주세요!")
        return ""


image_files = ["ide.png", "dis.png", "wal.png", "stu.png"]
base64_sources = [get_base64_image(img) for img in image_files]

fig = go.Figure()
SCALE = 2.0

exclude_keywords = [
    "계단", "화장실", "복도", "창고", "통로",
    "비상구", "현관", "미디어보관실", "홈베이스",
    "숙직실", "진입로", "교무실"
]

building_traces = []
all_room_data = []

rooms_1f = [
    ("1F_사회미디어", 2.0*SCALE, 12.0*SCALE, 0.0*SCALE, 7.2*SCALE, 1),
    ("1F_영어교사실", 12.0*SCALE, 18.0*SCALE, 0.0*SCALE, 7.2*SCALE, 1),
    ("1F_지능형수학교실", 18.0*SCALE, 26.0*SCALE, 0.0*SCALE, 7.2*SCALE, 1),
    ("1F_현관", 26.0*SCALE, 34.0*SCALE, 0.0*SCALE, 7.2*SCALE, 1),
    ("1F_행정실", 34.0*SCALE, 40.0*SCALE, 0.0*SCALE, 7.2*SCALE, 1),
    ("1F_교장실", 40.0*SCALE, 50.0*SCALE, 0.0*SCALE, 7.2*SCALE, 1),
    ("1F_교무센터", 50.0*SCALE, 58.0*SCALE, 0.0*SCALE, 7.2*SCALE, 1),
    ("1F_좌측비상구", 0.0*SCALE, 2.0*SCALE, 3.6*SCALE, 9.2*SCALE, 1),
    ("1F_복도", 2.0*SCALE, 58.0*SCALE, 7.2*SCALE, 9.2*SCALE, 1),
    ("1F_우측비상구", 58.0*SCALE, 60.0*SCALE, 3.6*SCALE, 9.2*SCALE, 1),
    ("1F_중앙계단진입로", 26.0*SCALE, 32.0*SCALE, 9.2*SCALE, 11.2*SCALE, 1),
    ("1F_숙직실", 17.2*SCALE, 21.6*SCALE, 11.2*SCALE, 15.6*SCALE, 1),
    ("1F_남자화장실", 21.6*SCALE, 26.0*SCALE, 9.2*SCALE, 16.4*SCALE, 1),
    ("1F_계단실", 26.0*SCALE, 32.0*SCALE, 11.2*SCALE, 16.4*SCALE, 1),
    ("1F_통로", 32.0*SCALE, 36.2*SCALE, 9.2*SCALE, 16.4*SCALE, 1),
    ("1F_방송실", 36.2*SCALE, 40.986*SCALE, 9.2*SCALE, 16.4*SCALE, 1),
    ("1F_여자화장실", 40.986*SCALE, 44.749*SCALE, 9.2*SCALE, 16.4*SCALE, 1),
    ("1F_창고인쇄실", 44.749*SCALE, 48.6*SCALE, 9.2*SCALE, 16.4*SCALE, 1)
]

rooms_2f = [
    ("2-6", 2.0*SCALE, 10.0*SCALE, 0.0*SCALE, 7.2*SCALE, 2),
    ("2-5", 10.0*SCALE, 18.0*SCALE, 0.0*SCALE, 7.2*SCALE, 2),
    ("2-4", 18.0*SCALE, 26.0*SCALE, 0.0*SCALE, 7.2*SCALE, 2),
    ("2-3", 26.0*SCALE, 34.0*SCALE, 0.0*SCALE, 7.2*SCALE, 2),
    ("2-2", 34.0*SCALE, 42.0*SCALE, 0.0*SCALE, 7.2*SCALE, 2),
    ("2F_교무실", 42.0*SCALE, 50.0*SCALE, 0.0*SCALE, 7.2*SCALE, 2),
    ("2-1", 50.0*SCALE, 58.0*SCALE, 0.0*SCALE, 7.2*SCALE, 2),
    ("2F_좌측비상계단", 0.0*SCALE, 2.0*SCALE, 3.6*SCALE, 9.2*SCALE, 2),
    ("2F_우측비상계단", 58.0*SCALE, 60.0*SCALE, 3.6*SCALE, 9.2*SCALE, 2),
    ("2F_복도", 2.0*SCALE, 58.0*SCALE, 7.2*SCALE, 9.2*SCALE, 2),
    ("2F_중앙계단진입로", 26.0*SCALE, 32.0*SCALE, 9.2*SCALE, 11.2*SCALE, 2),
    ("2F_여자화장실", 21.6*SCALE, 26.0*SCALE, 9.2*SCALE, 16.4*SCALE, 2),
    ("2F_계단", 26.0*SCALE, 32.0*SCALE, 11.2*SCALE, 16.4*SCALE, 2),
    ("2F_통로", 32.0*SCALE, 36.2*SCALE, 9.2*SCALE, 16.4*SCALE, 2),
    ("2F_남자화장실", 36.2*SCALE, 40.2*SCALE, 9.2*SCALE, 16.4*SCALE, 2),
    ("2F_홈베이스", 40.2*SCALE, 48.6*SCALE, 9.2*SCALE, 16.4*SCALE, 2)
]

rooms_3f = [
    ("1-6", 2.0*SCALE, 10.0*SCALE, 0.0*SCALE, 7.2*SCALE, 3),
    ("1-5", 10.0*SCALE, 18.0*SCALE, 0.0*SCALE, 7.2*SCALE, 3),
    ("1-4", 18.0*SCALE, 26.0*SCALE, 0.0*SCALE, 7.2*SCALE, 3),
    ("1-3", 26.0*SCALE, 34.0*SCALE, 0.0*SCALE, 7.2*SCALE, 3),
    ("1-2", 34.0*SCALE, 42.0*SCALE, 0.0*SCALE, 7.2*SCALE, 3),
    ("3F_교무실", 42.0*SCALE, 50.0*SCALE, 0.0*SCALE, 7.2*SCALE, 3),
    ("1-1", 50.0*SCALE, 58.0*SCALE, 0.0*SCALE, 7.2*SCALE, 3),
    ("3F_좌측비상계단", 0.0*SCALE, 2.0*SCALE, 3.6*SCALE, 9.2*SCALE, 3),
    ("3F_우측비상계단", 58.0*SCALE, 60.0*SCALE, 3.6*SCALE, 9.2*SCALE, 3),
    ("3F_복도", 2.0*SCALE, 58.0*SCALE, 7.2*SCALE, 9.2*SCALE, 3),
    ("3F_중앙계단진입로", 26.0*SCALE, 32.0*SCALE, 9.2*SCALE, 11.2*SCALE, 3),
    ("3F_여자화장실", 21.6*SCALE, 26.0*SCALE, 9.2*SCALE, 16.4*SCALE, 3),
    ("3F_계단", 26.0*SCALE, 32.0*SCALE, 11.2*SCALE, 16.4*SCALE, 3),
    ("3F_미디어보관실", 32.0*SCALE, 36.2*SCALE, 9.2*SCALE, 16.4*SCALE, 3),
    ("3F_남자화장실", 36.2*SCALE, 40.2*SCALE, 9.2*SCALE, 16.4*SCALE, 3),
    ("3F_홈베이스", 40.2*SCALE, 48.6*SCALE, 9.2*SCALE, 16.4*SCALE, 3)
]

rooms_4f = [
    ("4F_계단", 26.0*SCALE, 32.0*SCALE, 11.2*SCALE, 16.4*SCALE, 4)
]

all_room_data = rooms_1f + rooms_2f + rooms_3f + rooms_4f

BASE_FLOOR_COLORS = {
    1: '#d9d9d9',
    2: '#b3e0ff',
    3: '#e1b3ff',
    4: '#ffcc99'
}

for name, x_min, x_max, y_min, y_max, floor in all_room_data:
    z_min = (floor - 1) * 3.0 * SCALE
    z_max = floor * 3.0 * SCALE
    base_color = BASE_FLOOR_COLORS[floor]

    x = [x_min, x_max, x_max, x_min, x_min, x_max, x_max, x_min]
    y = [y_min, y_min, y_max, y_max, y_min, y_min, y_max, y_max]
    z = [z_min, z_min, z_min, z_min, z_max, z_max, z_max, z_max]

    i = [7, 0, 0, 0, 4, 4, 6, 6, 4, 0, 3, 2]
    j = [3, 4, 1, 2, 5, 6, 5, 2, 0, 1, 6, 3]
    k = [0, 7, 2, 3, 6, 7, 1, 1, 5, 5, 7, 6]

    center_x = (x_min + x_max) / 2
    center_y = (y_min + y_max) / 2
    center_z = (z_min + z_max) / 2

    mesh = go.Mesh3d(
        x=x, y=y, z=z, i=i, j=j, k=k,
        color=base_color, opacity=0.15,
        name=name, hovertemplate=f"<b>{name}</b><extra></extra>"
    )

    lines_x = [x_min, x_max, x_max, x_min, x_min, None, x_min, x_max, x_max, x_min, x_min, None, x_min, x_min, None, x_max, x_max, None, x_max, x_max, None, x_min, x_min]
    lines_y = [y_min, y_min, y_max, y_max, y_min, None, y_min, y_min, y_max, y_max, y_min, None, y_min, y_min, None, y_min, y_min, None, y_max, y_max, None, y_max, y_max]
    lines_z = [z_min, z_min, z_min, z_min, z_min, None, z_max, z_max, z_max, z_max, z_max, None, z_min, z_max, None, z_min, z_max, None, z_min, z_max, None, z_min, z_max]

    line = go.Scatter3d(
        x=lines_x, y=lines_y, z=lines_z,
        mode='lines',
        line=dict(color='#333333', width=1.5),
        showlegend=False
    )

    label = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z],
        mode='text', text=[name],
        textposition='middle center',
        textfont=dict(size=7, color='#111111'),
        showlegend=False
    )

    building_traces.extend([mesh, line, label])

aps_by_floor = {1: [], 2: [], 3: []}

for name, x_min, x_max, y_min, y_max, floor in all_room_data:
    is_classroom = not any(keyword in name for keyword in exclude_keywords)

    if is_classroom and floor in [1, 2, 3]:
        cx = (x_min + x_max) / 2
        cy = (
            y_max - 1.2*SCALE
            if y_max <= 7.2*SCALE
            else y_min + 1.2*SCALE
        )
        cz = (floor * 3.0 - 0.2) * SCALE
        aps_by_floor[floor].append((cx, cy, cz))

for f_num in [2, 3]:
    cz = (f_num * 3.0 - 0.2) * SCALE
    aps_by_floor[f_num].append((40.2*SCALE, 8.2*SCALE, cz))
    aps_by_floor[f_num].append((23.8*SCALE, 8.2*SCALE, cz))

infrastructure_traces = []
all_ap_x, all_ap_y, all_ap_z = [], [], []
all_cable_x, all_cable_y, all_cable_z = [], [], []

for f_num in [1, 2, 3]:
    ap_coords = aps_by_floor[f_num]

    for p in ap_coords:
        all_ap_x.append(p[0])
        all_ap_y.append(p[1])
        all_ap_z.append(p[2])

    server_x = 37.0 * SCALE
    server_y = 3.6 * SCALE
    server_z = 1.5 * SCALE
    corridor_y = 8.2 * SCALE
    shaft_x = 29.0 * SCALE

    for ax, ay, az in ap_coords:
        t_z = ((f_num - 1) * 3.0 + 1.5) * SCALE
        px = [server_x, server_x, shaft_x, shaft_x, shaft_x, ax, ax]
        py = [server_y, corridor_y, corridor_y, corridor_y, corridor_y, corridor_y, ay]
        pz = [server_z, server_z, 1.5*SCALE, 1.5*SCALE, t_z, t_z, az]

        all_cable_x.extend(px + [None])
        all_cable_y.extend(py + [None])
        all_cable_z.extend(pz + [None])

marker = go.Scatter3d(
    x=all_ap_x, y=all_ap_y, z=all_ap_z,
    mode='markers',
    marker=dict(size=6, color='red', symbol='diamond'),
    name="AP"
)

cable = go.Scatter3d(
    x=all_cable_x, y=all_cable_y, z=all_cable_z,
    mode='lines',
    line=dict(color='lime', width=3),
    name="유선 랜선"
)

infrastructure_traces.extend([marker, cable])


def get_smooth_gradient_color(rssi, hardware=False):
    """RSSI를 색상으로 변환한다. 노란색 영역을 넓히고, AP 사양 반영 단계는 초록색 기준을 더 엄격하게 적용한다."""
    if hardware:
        strong_threshold = -45
        good_threshold = -57
        yellow_threshold = -88
    else:
        strong_threshold = -55
        good_threshold = -65
        yellow_threshold = -88

    if rssi >= strong_threshold:
        return '#047857'
    elif rssi >= good_threshold:
        return '#10B981'
    elif rssi >= yellow_threshold:
        return '#FACC15'
    elif rssi >= -93:
        return '#FCA5A5'
    elif rssi >= -100:
        return '#EF4444'
    else:
        return '#991B1B'


def is_corridor_ap(ax, ay):
    corridor_ap_x = (23.8 * SCALE, 40.2 * SCALE)
    return (
        abs(ay - 8.2 * SCALE) < 0.01
        and any(abs(ax - target_x) < 0.01 for target_x in corridor_ap_x)
    )


@lru_cache(maxsize=200000)
def count_walls_smooth(ax, ay, x, y, floor):
    wall_count = 0.0
    min_x, max_x = min(ax, x), max(ax, x)
    corridor_y1 = 7.2 * SCALE
    corridor_y2 = 9.2 * SCALE

    if (corridor_y1 <= ay <= corridor_y2) and (corridor_y1 <= y <= corridor_y2):
        return 0.0

    for name, r_xmin, r_xmax, r_ymin, r_ymax, r_floor in all_room_data:
        if r_floor != floor:
            continue
        if min_x < r_xmin < max_x:
            wall_count += 1.0
        if min_x < r_xmax < max_x:
            wall_count += 1.0

    if (ay < corridor_y1 and y > corridor_y1) or (ay > corridor_y1 and y < corridor_y1):
        wall_count += 1.0
    if (ay < corridor_y2 and y > corridor_y2) or (ay > corridor_y2 and y < corridor_y2):
        wall_count += 1.0

    return wall_count


ideal_wave_traces = []
distance_wave_traces = []
wall_wave_traces = []
hardware_rssi_traces = []
student_load_traces = []


def create_ideal_diffraction_cloud(ap_coords):
    px, py, pz = [], [], []

    for ax, ay, az in ap_coords:
        corridor = is_corridor_ap(ax, ay)

        if corridor:
            rx, ry, rz = 21.0*SCALE, 3.2*SCALE, 2.8*SCALE
        else:
            rx, ry, rz = 7.0*SCALE, 9.5*SCALE, 3.0*SCALE

        xs = np.linspace(-rx, rx, 28 if corridor else 25)
        ys = np.linspace(-ry, ry, 13 if corridor else 25)
        zs = np.linspace(-rz, rz, 8)

        for x_off in xs:
            for y_off in ys:
                for z_off in zs:
                    if (x_off/rx)**2 + (y_off/ry)**2 + (z_off/rz)**2 <= 1.0:
                        x, y, z = ax + x_off, ay + y_off, az + z_off
                        if z >= 0:
                            px.append(x)
                            py.append(y)
                            pz.append(z)

    return go.Scatter3d(
        x=px, y=py, z=pz,
        mode='markers',
        marker=dict(size=1.0, color='#10B981', opacity=0.28),
        hoverinfo='skip',
        visible=False,
        showlegend=False
    )


def create_distance_attenuation_cloud(ap_coords):
    px, py, pz, colors = [], [], [], []

    for ax, ay, az in ap_coords:
        corridor = is_corridor_ap(ax, ay)

        if corridor:
            rx, ry, rz = 21.0*SCALE, 3.2*SCALE, 2.8*SCALE
        else:
            rx, ry, rz = 7.0*SCALE, 9.5*SCALE, 3.0*SCALE

        xs = np.linspace(-rx, rx, 28 if corridor else 25)
        ys = np.linspace(-ry, ry, 13 if corridor else 25)
        zs = np.linspace(-rz, rz, 8)

        for x_off in xs:
            for y_off in ys:
                for z_off in zs:
                    if (x_off/rx)**2 + (y_off/ry)**2 + (z_off/rz)**2 <= 1.0:
                        x, y, z = ax + x_off, ay + y_off, az + z_off

                        if z < 0:
                            continue

                        distance = np.sqrt(x_off**2 + y_off**2 + z_off**2) / SCALE
                        rssi = -38.0 - (distance * 5.2)

                        px.append(x)
                        py.append(y)
                        pz.append(z)
                        colors.append(get_smooth_gradient_color(rssi))

    return go.Scatter3d(
        x=px, y=py, z=pz,
        mode='markers',
        marker=dict(size=1.0, color=colors, opacity=0.28),
        hoverinfo='skip',
        visible=False,
        showlegend=False
    )


def create_wall_attenuation_cloud(ap_coords, floor_num):
    px, py, pz, colors = [], [], [], []

    for ax, ay, az in ap_coords:
        corridor = is_corridor_ap(ax, ay)

        if corridor:
            rx, ry, rz = 21.0*SCALE, 3.2*SCALE, 2.8*SCALE
        else:
            rx, ry, rz = 9.0*SCALE, 12.0*SCALE, 3.0*SCALE

        xs = np.linspace(-rx, rx, 30 if corridor else 27)
        ys = np.linspace(-ry, ry, 13 if corridor else 27)
        zs = np.linspace(-rz, rz, 8)

        for x_off in xs:
            for y_off in ys:
                for z_off in zs:
                    if (x_off/rx)**2 + (y_off/ry)**2 + (z_off/rz)**2 <= 1.0:
                        x, y, z = ax + x_off, ay + y_off, az + z_off

                        if z < 0:
                            continue

                        distance = np.sqrt(x_off**2 + y_off**2 + z_off**2) / SCALE
                        walls = count_walls_smooth(ax, ay, x, y, floor_num)
                        rssi = -38.0 - (distance * 3.2) - (walls * 6.5)

                        px.append(x)
                        py.append(y)
                        pz.append(z)
                        colors.append(get_smooth_gradient_color(rssi))

    return go.Scatter3d(
        x=px, y=py, z=pz,
        mode='markers',
        marker=dict(size=1.0, color=colors, opacity=0.28),
        hoverinfo='skip',
        visible=False,
        showlegend=False
    )


ESTIMATED_AP_TX_POWER_DBM = 17.0
ESTIMATED_AP_ANTENNA_GAIN_DBI = 4.0
CLIENT_ANTENNA_GAIN_DBI = -2.0
WIFI_FREQUENCY_MHZ = 5500.0
INDOOR_PATH_LOSS_EXPONENT = 3.0
ESTIMATED_WALL_LOSS_DB = 6.5
MIN_DISTANCE_M = 1.0


def calculate_hardware_based_rssi(distance_m, wall_count):
    distance = max(float(distance_m), MIN_DISTANCE_M)
    fspl_at_1m = 32.44 + 20.0*np.log10(WIFI_FREQUENCY_MHZ) - 60.0
    distance_loss = (
        fspl_at_1m
        + 10.0*INDOOR_PATH_LOSS_EXPONENT*np.log10(distance)
    )
    eirp = ESTIMATED_AP_TX_POWER_DBM + ESTIMATED_AP_ANTENNA_GAIN_DBI
    wall_loss = max(0.0, float(wall_count))*ESTIMATED_WALL_LOSS_DB
    rssi = eirp + CLIENT_ANTENNA_GAIN_DBI - distance_loss - wall_loss
    return max(-110.0, min(-10.0, float(rssi)))


ORIGINAL_BASE_RSSI_DBM = -38.0
ESTIMATED_BASE_RSSI_DBM = calculate_hardware_based_rssi(MIN_DISTANCE_M, 0)
AP_SPEC_RSSI_DIFFERENCE_DB = abs(
    ORIGINAL_BASE_RSSI_DBM - ESTIMATED_BASE_RSSI_DBM
)


def create_hardware_adjusted_wall_cloud(ap_coords, floor_num):
    px, py, pz, colors = [], [], [], []

    for ax, ay, az in ap_coords:
        corridor = is_corridor_ap(ax, ay)

        if corridor:
            rx, ry, rz = 21.0*SCALE, 3.2*SCALE, 2.8*SCALE
        else:
            rx, ry, rz = 9.0*SCALE, 12.0*SCALE, 3.0*SCALE

        xs = np.linspace(-rx, rx, 30 if corridor else 27)
        ys = np.linspace(-ry, ry, 13 if corridor else 27)
        zs = np.linspace(-rz, rz, 8)

        for x_off in xs:
            for y_off in ys:
                for z_off in zs:
                    if (x_off/rx)**2 + (y_off/ry)**2 + (z_off/rz)**2 <= 1.0:
                        x, y, z = ax + x_off, ay + y_off, az + z_off

                        if z < 0:
                            continue

                        distance = np.sqrt(x_off**2 + y_off**2 + z_off**2) / SCALE
                        walls = count_walls_smooth(ax, ay, x, y, floor_num)

                        original_rssi = (
                            ORIGINAL_BASE_RSSI_DBM
                            - (distance * 3.2)
                            - (walls * 6.5)
                        )

                        adjusted_rssi = original_rssi - AP_SPEC_RSSI_DIFFERENCE_DB

                        px.append(x)
                        py.append(y)
                        pz.append(z)
                        colors.append(get_smooth_gradient_color(adjusted_rssi, hardware=True))

    return go.Scatter3d(
        x=px, y=py, z=pz,
        mode='markers',
        marker=dict(size=1.0, color=colors, opacity=0.28),
        hoverinfo='skip',
        visible=False,
        showlegend=False
    )


def get_congestion_penalty(utilization):
    congestion_level = min(1.0, max(0.0, utilization/75.0))
    return 35.0*(congestion_level**1.5)


INITIAL_STUDENT_COUNT = 10
AVERAGE_TRAFFIC_PER_STUDENT = 3.0
AP_CAPACITY_MBPS = 100.0


def get_congestion_color(utilization):
    level = min(1.0, max(0.0, utilization/75.0))
    green = (16, 185, 129)
    yellow = (250, 204, 21)
    red = (239, 68, 68)

    if level < 0.25:
        t = level/0.25
        start, end = green, yellow
    elif level <= 0.75:
        return '#{:02X}{:02X}{:02X}'.format(*yellow)
    else:
        t = (level - 0.75)/0.25
        start, end = yellow, red

    rgb = tuple(round(a + (b-a)*t) for a, b in zip(start, end))
    return '#{:02X}{:02X}{:02X}'.format(*rgb)


def create_student_load_cloud_selective(ap_coords, floor_num, student_count):
    px, py, pz = [], [], []

    required_mbps = student_count*AVERAGE_TRAFFIC_PER_STUDENT
    utilization = required_mbps/AP_CAPACITY_MBPS*100.0
    congestion_color = get_congestion_color(utilization)

    for ax, ay, az in ap_coords:
        corridor = is_corridor_ap(ax, ay)

        if corridor:
            rx, ry, rz = 21.0*SCALE, 3.2*SCALE, 2.8*SCALE
        else:
            rx, ry, rz = 9.0*SCALE, 12.0*SCALE, 3.0*SCALE

        xs = np.linspace(-rx, rx, 30 if corridor else 27)
        ys = np.linspace(-ry, ry, 13 if corridor else 27)
        zs = np.linspace(-rz, rz, 8)

        for x_off in xs:
            for y_off in ys:
                for z_off in zs:
                    if (x_off/rx)**2 + (y_off/ry)**2 + (z_off/rz)**2 <= 1.0:
                        x, y, z = ax + x_off, ay + y_off, az + z_off

                        if z < 0:
                            continue

                        px.append(x)
                        py.append(y)
                        pz.append(z)

    return go.Scatter3d(
        x=px, y=py, z=pz,
        mode='markers',
        marker=dict(size=1.2, color=congestion_color, opacity=0.42),
        hoverinfo='skip',
        visible=False,
        showlegend=False
    )


for f_num in [1, 2, 3]:
    ideal_wave_traces.append(create_ideal_diffraction_cloud(aps_by_floor[f_num]))
    distance_wave_traces.append(create_distance_attenuation_cloud(aps_by_floor[f_num]))
    wall_wave_traces.append(create_wall_attenuation_cloud(aps_by_floor[f_num], f_num))
    hardware_rssi_traces.append(create_hardware_adjusted_wall_cloud(aps_by_floor[f_num], f_num))
    student_load_traces.append(
        create_student_load_cloud_selective(
            aps_by_floor[f_num], f_num, INITIAL_STUDENT_COUNT
        )
    )


all_traces = (
    building_traces
    + infrastructure_traces
    + ideal_wave_traces
    + distance_wave_traces
    + wall_wave_traces
    + hardware_rssi_traces
    + student_load_traces
)

for t in all_traces:
    fig.add_trace(t)

len_b = len(building_traces)
len_i = len(infrastructure_traces)
len_w = len(ideal_wave_traces)
len_dw = len(distance_wave_traces)
len_ww = len(wall_wave_traces)
len_hw = len(hardware_rssi_traces)
len_sw = len(student_load_traces)

student_trace_start = len_b + len_i + len_w + len_dw + len_ww + len_hw

congestion_frames = []

for student_count in range(26):
    required_mbps = student_count*AVERAGE_TRAFFIC_PER_STUDENT
    utilization = required_mbps/AP_CAPACITY_MBPS*100.0
    congestion_color = get_congestion_color(utilization)

    frame_data = []

    for trace in student_load_traces:
        frame_data.append(
            go.Scatter3d(
                marker=dict(
                    color=congestion_color,
                    size=1.2,
                    opacity=0.42
                ),
                visible=True
            )
        )

    congestion_frames.append(
        go.Frame(
            name=f"students_{student_count}",
            data=frame_data,
            traces=[student_trace_start + i for i in range(3)]
        )
    )

fig.frames = congestion_frames

student_slider_steps = []

for student_count in range(26):
    student_slider_steps.append(
        dict(
            method="animate",
            label=str(student_count),
            args=[
                [f"students_{student_count}"],
                {
                    "mode": "immediate",
                    "frame": {"duration": 0, "redraw": True},
                    "transition": {"duration": 0}
                }
            ]
        )
    )


def make_visibility(show_ideal=False, show_distance=False, show_walls=False,
                    show_hardware=False, show_congestion=False):
    return (
        [True]*len_b + [True]*len_i
        + [show_ideal]*len_w
        + [show_distance]*len_dw
        + [show_walls]*len_ww
        + [show_hardware]*len_hw
        + [show_congestion]*len_sw
    )


vis_step0 = make_visibility()
vis_step1 = make_visibility(show_ideal=True)
vis_step2 = make_visibility(show_distance=True)
vis_step3 = make_visibility(show_walls=True)
vis_step4 = make_visibility(show_hardware=True)
vis_step5 = make_visibility(show_congestion=True)

legend_colors = [
    '#991B1B',
    '#EF4444',
    '#FCA5A5',
    '#FACC15',
    '#A3E635',
    '#10B981',
    '#047857'
]

y_start, y_end = 0.28, 0.88
bar_height = (y_end-y_start)/len(legend_colors)
gradient_shapes = []

for i, color in enumerate(legend_colors):
    current_y0 = y_start + i*bar_height
    current_y1 = current_y0 + bar_height

    gradient_shapes.append(
        dict(
            type="rect",
            xref="paper",
            yref="paper",
            x0=0.885,
            x1=0.910,
            y0=current_y0,
            y1=current_y1,
            line=dict(color=color, width=0),
            fillcolor=color
        )
    )

gradient_shapes.append(
    dict(
        type="rect",
        xref="paper",
        yref="paper",
        x0=0.885,
        x1=0.910,
        y0=y_start,
        y1=y_end,
        line=dict(color="#333333", width=1),
        fillcolor="rgba(0,0,0,0)"
    )
)

congestion_legend_colors = ['#10B981', '#FACC15', '#EF4444']
congestion_legend_labels = ['낮음', '보통', '높음']
congestion_bar_height = (y_end-y_start)/len(congestion_legend_colors)

for i, color in enumerate(congestion_legend_colors):
    current_y0 = y_start + i*congestion_bar_height
    current_y1 = current_y0 + congestion_bar_height

    gradient_shapes.append(
        dict(
            type="rect",
            xref="paper",
            yref="paper",
            x0=0.885,
            x1=0.910,
            y0=current_y0,
            y1=current_y1,
            line=dict(color=color, width=0),
            fillcolor=color,
            visible=False
        )
    )

gradient_shapes.append(
    dict(
        type="rect",
        xref="paper",
        yref="paper",
        x0=0.885,
        x1=0.910,
        y0=y_start,
        y1=y_end,
        line=dict(color="#333333", width=1),
        fillcolor="rgba(0,0,0,0)",
        visible=False
    )
)

rssi_legend_updates = {
    **{f"shapes[{i}].visible": True for i in range(8)},
    **{f"shapes[{i}].visible": False for i in range(8, 12)},
    **{f"annotations[{i}].visible": True for i in range(6)},
    **{f"annotations[{i}].visible": False for i in range(8, 12)}
}

congestion_legend_updates = {
    **{f"shapes[{i}].visible": False for i in range(8)},
    **{f"shapes[{i}].visible": True for i in range(8, 12)},
    **{f"annotations[{i}].visible": False for i in range(6)},
    **{f"annotations[{i}].visible": True for i in range(8, 12)}
}

fig.update_layout(
    title=dict(
        text="학교 3D 와이파이 시뮬레이터 (Base64 이미지 자동 연동)",
        x=0.02,
        xanchor="left"
    ),
    images=[
        dict(
            source=base64_sources[0],
            xref="paper", yref="paper",
            x=0.615, y=0.78,
            sizex=0.285, sizey=0.38,
            xanchor="left", yanchor="top",
            sizing="contain", layer="above",
            visible=False
        ),
        dict(
            source=base64_sources[1],
            xref="paper", yref="paper",
            x=0.615, y=0.78,
            sizex=0.285, sizey=0.38,
            xanchor="left", yanchor="top",
            sizing="contain", layer="above",
            visible=False
        ),
        dict(
            source=base64_sources[2],
            xref="paper", yref="paper",
            x=0.615, y=0.78,
            sizex=0.285, sizey=0.38,
            xanchor="left", yanchor="top",
            sizing="contain", layer="above",
            visible=False
        ),
        dict(
            source=base64_sources[3],
            xref="paper", yref="paper",
            x=0.615, y=0.78,
            sizex=0.285, sizey=0.38,
            xanchor="left", yanchor="top",
            sizing="contain", layer="above",
            visible=False
        )
    ],
    updatemenus=[
        dict(
            type="buttons",
            direction="left",
            x=0.02,
            y=1.12,
            xanchor="left",
            yanchor="top",
            showactive=True,
            buttons=[
                dict(
                    label="1. 기본 뼈대",
                    method="update",
                    args=[
                        {"visible": vis_step0},
                        {
                            "title.text": "학교 건물 구조 및 유선 백본망 뼈대",
                            "images[0].visible": False,
                            "images[1].visible": False,
                            "images[2].visible": False,
                            "images[3].visible": False,
                            "sliders[0].visible": False,
                            **rssi_legend_updates
                        }
                    ]
                ),
                dict(
                    label="2. 이상적 전파",
                    method="update",
                    args=[
                        {"visible": vis_step1},
                        {
                            "title.text": "이상적 전파 확산 시뮬레이션",
                            "images[0].visible": True,
                            "images[1].visible": False,
                            "images[2].visible": False,
                            "images[3].visible": False,
                            "sliders[0].visible": False,
                            **rssi_legend_updates
                        }
                    ]
                ),
                dict(
                    label="3. 거리 감쇄",
                    method="update",
                    args=[
                        {"visible": vis_step2},
                        {
                            "title.text": "강화된 거리 비례 감쇄 시뮬레이션",
                            "images[0].visible": False,
                            "images[1].visible": True,
                            "images[2].visible": False,
                            "images[3].visible": False,
                            "sliders[0].visible": False,
                            **rssi_legend_updates
                        }
                    ]
                ),
                dict(
                    label="4. 벽 감쇄",
                    method="update",
                    args=[
                        {"visible": vis_step3},
                        {
                            "title.text": "벽 통과에 따른 감쇄 시뮬레이션",
                            "images[0].visible": False,
                            "images[1].visible": False,
                            "images[2].visible": True,
                            "images[3].visible": False,
                            "sliders[0].visible": False,
                            **rssi_legend_updates
                        }
                    ]
                ),
                dict(
                    label="5. AP 사양 반영 RSSI",
                    method="update",
                    args=[
                        {"visible": vis_step4},
                        {
                            "title.text": "추정 AP 사양 기준값 차감 RSSI (기존 벽 감쇄 + 사양 차이 반영)",
                            "images[0].visible": False,
                            "images[1].visible": False,
                            "images[2].visible": False,
                            "images[3].visible": False,
                            "sliders[0].visible": False,
                            **rssi_legend_updates
                        }
                    ]
                ),
                dict(
                    label="6. 네트워크 혼잡도",
                    method="update",
                    args=[
                        {"visible": vis_step5},
                        {
                            "title.text": "전체 AP 구간 네트워크 혼잡도 시뮬레이션",
                            "images[0].visible": False,
                            "images[1].visible": False,
                            "images[2].visible": False,
                            "images[3].visible": True,
                            "sliders[0].visible": True,
                            **congestion_legend_updates
                        }
                    ]
                )
            ]
        )
    ],
    sliders=[
        dict(
            active=INITIAL_STUDENT_COUNT,
            visible=False,
            x=0.615,
            y=0.18,
            len=0.32,
            xanchor="left",
            yanchor="middle",
            currentvalue=dict(
                prefix="전체 AP 공통 학생 수: ",
                suffix="명",
                visible=True
            ),
            pad=dict(t=10, b=10),
            steps=student_slider_steps
        )
    ],
    legend=dict(
        x=0.615,
        y=1.02,
        xanchor="left",
        yanchor="top",
        orientation="h",
        bgcolor="rgba(255,255,255,0.85)",
        bordercolor="#cccccc",
        borderwidth=1,
        font=dict(size=11)
    ),
    scene=dict(
        domain=dict(x=[0.0, 0.59], y=[0.02, 0.98]),
        xaxis=dict(
            title="가로 (m)",
            range=[-15*SCALE, 75*SCALE]
        ),
        yaxis=dict(
            title="세로 (m)",
            range=[-5*SCALE, 20*SCALE]
        ),
        zaxis=dict(
            title="높이 (m)",
            range=[0, 12*SCALE]
        ),
        aspectmode="data",
        bgcolor="rgba(250,250,250,1)",
        camera=dict(eye=dict(x=-1.5, y=-1.8, z=1.2))
    ),
    shapes=gradient_shapes,
    annotations=[
        dict(
            xref="paper", yref="paper",
            x=0.898, y=0.92,
            text="<b>와이파이 전파 세기</b>",
            showarrow=False,
            xanchor="center",
            font=dict(size=12, color="#222222")
        ),
        dict(
            xref="paper", yref="paper",
            x=0.918, y=0.88,
            text="매우 강함: -55 dBm 이상 (5번은 -45 이상)",
            showarrow=False,
            xanchor="left",
            font=dict(size=9, color="#047857")
        ),
        dict(
            xref="paper", yref="paper",
            x=0.918, y=0.73,
            text="강함: -55 ~ -65 dBm (5번은 -45 ~ -57)",
            showarrow=False,
            xanchor="left",
            font=dict(size=9, color="#059669")
        ),
        dict(
            xref="paper", yref="paper",
            x=0.918, y=0.58,
            text="보통: -65 ~ -88 dBm (노란색 구간 확대)",
            showarrow=False,
            xanchor="left",
            font=dict(size=9, color="#65A30D")
        ),
        dict(
            xref="paper", yref="paper",
            x=0.918, y=0.43,
            text="약함: -88 ~ -93 dBm",
            showarrow=False,
            xanchor="left",
            font=dict(size=9, color="#A16207")
        ),
        dict(
            xref="paper", yref="paper",
            x=0.918, y=0.28,
            text="매우 약함: -93 dBm 미만 (빨강 명암으로 세분화)",
            showarrow=False,
            xanchor="left",
            font=dict(size=9, color="#DC2626")
        ),
        dict(
            xref="paper", yref="paper",
            x=0.755, y=0.31,
            text="<b>단계별 설명 이미지 · 혼잡도는 아래 슬라이더로 조절</b>",
            showarrow=False,
            xanchor="center",
            font=dict(size=13, color="#222222")
        ),
        dict(
            xref="paper", yref="paper",
            x=0.78, y=0.08,
            text=f"5번: 추정 사양 기준값 차이 {AP_SPEC_RSSI_DIFFERENCE_DB:.1f} dB를 기존 RSSI에서 차감 · 혼잡도는 별도 표시",
            showarrow=False,
            xanchor="center",
            font=dict(size=10, color="#555555")
        ),
        dict(
            xref="paper", yref="paper",
            x=0.898, y=0.92,
            text="<b>네트워크 혼잡도</b>",
            showarrow=False,
            xanchor="center",
            font=dict(size=12, color="#222222"),
            visible=False
        ),
        dict(
            xref="paper", yref="paper",
            x=0.918, y=0.38,
            text="낮음: 여유 있는 상태",
            showarrow=False,
            xanchor="left",
            font=dict(size=9, color="#059669"),
            visible=False
        ),
        dict(
            xref="paper", yref="paper",
            x=0.918, y=0.58,
            text="보통: 사용량 증가",
            showarrow=False,
            xanchor="left",
            font=dict(size=9, color="#A16207"),
            visible=False
        ),
        dict(
            xref="paper", yref="paper",
            x=0.918, y=0.78,
            text="높음: 혼잡 상태",
            showarrow=False,
            xanchor="left",
            font=dict(size=9, color="#DC2626"),
            visible=False
        )
    ],
    margin=dict(l=10, r=15, b=10, t=95),
    paper_bgcolor="white",
    plot_bgcolor="white",
    height=850,
    width=1500,
    autosize=True
)

fig.show()