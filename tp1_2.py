import cv2
import numpy as np

def find_ball(h, s, v):
    global img_display

    # Reset de l'affichage à chaque appel pour éviter accumulation
    img_display = img_bgr.copy()

    mask = np.zeros((height, width), dtype=np.uint8)
    tolerance = 150  

    # Colorier pixels proches ET créer masque
    for y in range(height):
        for x in range(width):
            h2, s2, v2 = img_hsv[y, x]
            diff = abs(int(h) - int(h2)) + abs(int(s) - int(s2)) + abs(int(v) - int(v2))
            if diff < tolerance:
                mask[y, x] = 255
                img_display[y, x] = [0, 0, 255] 


    # Nettoyage morphologique
    kernel = np.ones((5, 5), np.uint8)
    mask_clean = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask_clean = cv2.morphologyEx(mask_clean, cv2.MORPH_CLOSE, kernel)

    # Trouver contours
    contours, _ = cv2.findContours(mask_clean, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    largest_contour = max(contours, key=cv2.contourArea)
    area = cv2.contourArea(largest_contour)

    (x, y), radius = cv2.minEnclosingCircle(largest_contour)
    center = (int(x), int(y))
    radius = int(radius)

    print(f"Cercle détecté : centre={center}, rayon={radius}")

    # Dessiner cercle et centre
    cv2.circle(img_display, center, radius, (0, 255, 0), 2)  # vert
    cv2.circle(img_display, center, 2, (255, 0, 0), -1)      # bleu

    cv2.imshow('Image', img_display)

def get_pixel_color(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        h, s, v = img_hsv[y, x]
        find_ball(h, s, v)

img_bgr = cv2.imread('balle_small.jpg')
if img_bgr is None:
    print("Image non trouvée.")
    exit()

img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
img_display = img_bgr.copy()
height, width, _ = img_hsv.shape

cv2.namedWindow('Image')
cv2.setMouseCallback('Image', get_pixel_color)

cv2.imshow('Image', img_display)
cv2.waitKey(0)
cv2.destroyAllWindows()
 