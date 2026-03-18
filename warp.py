import numpy as np

def warp_image(image, angle, scale_x, scale_y):
    height, width = image.shape[:2]
    center_x, center_y = width / 2.0, height / 2.0
    output = np.zeros_like(image)
    
    rad = np.radians(-angle)
    cos_a = np.cos(rad)
    sin_a = np.sin(rad)
    
    for i in range(height):
        for j in range(width):
            x = j + 0.5 - center_x
            y = i + 0.5 - center_y
            
            src_x = (x * cos_a / scale_x + y * sin_a / scale_y) + center_x - 0.5
            src_y = (-x * sin_a / scale_x + y * cos_a / scale_y) + center_y - 0.5
            
            x0 = int(np.floor(src_x))
            y0 = int(np.floor(src_y))
            x1 = x0 + 1
            y1 = y0 + 1
            
            if 0 <= x0 < width - 1 and 0 <= y0 < height - 1:
                dx = src_x - x0
                dy = src_y - y0
                
                weight00 = (1 - dx) * (1 - dy)
                weight10 = dx * (1 - dy)
                weight01 = (1 - dx) * dy
                weight11 = dx * dy
                
                output[i, j] = weight00 * image[y0, x0] + \
                              weight10 * image[y0, x1] + \
                              weight01 * image[y1, x0] + \
                              weight11 * image[y1, x1]
    return output