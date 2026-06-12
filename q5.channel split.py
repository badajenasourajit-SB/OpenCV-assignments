import cv2
import numpy as np

img = cv2.imread("OpenCV tasks/Green.jpg")

b, g, r = cv2.split(img)

cv2.imshow("Blue", b)
cv2.imshow("Green", g)
cv2.imshow("Red", r)

zero = np.zeros_like(g)

merged = cv2.merge([b, zero, r])

cv2.imshow("Merged Without Green", merged)

cv2.imwrite("OpenCV tasks\merged_without_green.jpg", merged)

cv2.waitKey(0)
cv2.destroyAllWindows()