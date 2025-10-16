from shapely.geometry import Point, Polygon

corners = [
    [76.3820458531885, 15.27475720497073],
    [76.38224963821082, 15.274762848588734],
    [76.3820692543394, 15.27439413189333],
    [76.38225548849854, 15.274409181567048]
]

office_polygon = Polygon(corners)

buffered_polygon = office_polygon.buffer(0.00005)

a=[15.274599495418268, 76.38229384449001]
staff_point = Point(a[1],a[0])

print(buffered_polygon.contains(staff_point))  # Output: False
