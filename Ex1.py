import cv2
import numpy as np
import warp

def update(val):
    try:
        angle = cv2.getTrackbarPos('Rotation', 'Image Transform')
        sx = cv2.getTrackbarPos('Scale X', 'Image Transform') / 100.0
        sy = cv2.getTrackbarPos('Scale Y', 'Image Transform') / 100.0
        
        if sx == 0: sx = 0.01
        if sy == 0: sy = 0.01
        
        res = warp.warp_image(img, angle, sx, sy)
        cv2.imshow('Image Transform', res)
    except:
        pass

img = cv2.imread('beach.jpg.webp')

if img is not None:
    cv2.namedWindow('Image Transform')
    cv2.createTrackbar('Rotation', 'Image Transform', 0, 360, update)
    cv2.createTrackbar('Scale X', 'Image Transform', 100, 200, update)
    cv2.createTrackbar('Scale Y', 'Image Transform', 100, 200, update)
    cv2.imshow('Image Transform', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()