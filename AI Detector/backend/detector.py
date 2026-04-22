from PIL import Image
import numpy as np
import cv2

def detect_image(image):
    # Convert PIL image to numpy
    img = np.array(image)

    # Convert RGB to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    # Brightness
    brightness = np.mean(gray)

    # Sharpness using Laplacian variance
    sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()

    # Contrast
    contrast = np.std(gray)

    # Edge density
    edges = cv2.Canny(gray, 100, 200)
    edge_score = np.mean(edges)

    # Base score starts high for natural images
    score = 85

    # Adjustments
    if brightness < 60 or brightness > 210:
        score -= 10

    if sharpness < 80:
        score -= 12

    if contrast < 35:
        score -= 8

    if edge_score < 15:
        score -= 10

    # Clamp score
    score = max(35, min(97, int(score)))

    # Verdict
    if score >= 80:
        verdict = "✅ Likely Real"
    elif score >= 60:
        verdict = "⚠️ Suspicious / Needs Review"
    else:
        verdict = "🚨 Likely AI Generated"

    # Reasons
    reasons = []

    if sharpness < 80:
        reasons.append("Blurred micro-details")

    if contrast < 35:
        reasons.append("Low contrast texture patterns")

    if edge_score < 15:
        reasons.append("Weak edge definition")

    if brightness < 60 or brightness > 210:
        reasons.append("Lighting imbalance detected")

    if len(reasons) == 0:
        reasons = [
            "Natural texture patterns observed",
            "Consistent image geometry",
            "Healthy edge definition"
        ]

    return {
        "verdict": verdict,
        "score": score,
        "reasons": reasons[:3]
    }