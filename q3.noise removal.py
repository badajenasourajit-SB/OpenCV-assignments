import cv2

img = cv2.imread("OpenCV tasks/noise.jpg")

denoised = cv2.GaussianBlur(img, (5, 5), 0)
cv2.imwrite("OpenCV tasks/denoised.jpg",denoised)

h, w, c = img.shape

pixels = h * w

print("Height:", h)
print("Width:", w)
print("Total Pixels:", pixels)

cv2.imshow("Original", img)
cv2.imshow("Denoised", denoised)

cv2.waitKey(0)
cv2.destroyAllWindows()