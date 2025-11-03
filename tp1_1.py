import cv2

def find_ball(h, s, v):
    for y in range(height-1):
        for x in range(width-1):
            h2, s2, v2 = img_hsv[y, x]
            #print(f"Couleur HSV au point ({x}, {y}) : ({h2}, {s2}, {v2})")
            if (abs(int(h) - int(h2)) + abs(int(s) - int(s2)) + abs(int(v) - int(v2)) < 150):
                img_display[y,x] = [0,0,255]
    cv2.imshow('Image', img_display)

def get_pixel_color(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        # Lire la couleur BGR du pixel
        h, s, v = img_hsv[y, x]
        print(f"Couleur HSV au point ({x}, {y}) : ({h}, {s}, {v})")

        find_ball(h,s,v)

#récup l'image et convertit en hsv
img_bgr = cv2.imread('balle_small.jpg') 
img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
img_display = img_bgr.copy()
height, width, onsenfout = img_hsv.shape

#Crée une fenêtre et lie la fonction de clic
cv2.namedWindow('Image')
cv2.setMouseCallback('Image', get_pixel_color)

#Affiche l'image jusqu'au clic
cv2.imshow('Image', img_display)
cv2.waitKey(0)
cv2.destroyAllWindows()





