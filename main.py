import cv2
import numpy as np

PATH='Test_Image.jpg'
image= cv2.imread(PATH)
print(type(image))

cv2.imshow("window",image)

cv2.waitKey(0)          # Wait indefinitely until a key is pressed
cv2.destroyAllWindows() 