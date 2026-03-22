def area_sum(rectangles):
    area_sum = 0

    for dict in rectangles:
        area_sum += dict["height"] * dict["width"]

    return area_sum
