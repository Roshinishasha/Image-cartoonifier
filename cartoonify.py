import cv2

# Read image
img = cv2.imread("photo.jpg")

# Resize for display
img = cv2.resize(img, (600, 400))

# ---- Pencil outline ----
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray_blur = cv2.medianBlur(gray, 5)

edges = cv2.adaptiveThreshold(
    gray_blur,
    255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    11,
    11
)

# ---- Smooth colors ----
color = cv2.bilateralFilter(img, 11, 350, 350
)

# ---- Combine outline + color ----
cartoon = cv2.bitwise_and(color, color, mask=edges)

# Show final cartoon
cv2.imshow("My Cartoon Image 🎨", cartoon)
cv2.waitKey(0)
cv2.destroyAllWindows()
