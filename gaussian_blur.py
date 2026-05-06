from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter

def gaussian_blur_tool(image_path: str, sigma: float = 2.0) -> str:
    """
    Applies Gaussian blur to an image.
    Args:
        image_path: Path to the input image
        sigma: Blur intensity
    Returns:
        Path to blurred image
    """
    img = Image.open(image_path)
    arr = np.array(img)

    blurred = gaussian_filter(arr, sigma=sigma)

    output_path = "blurred_output.png"
    Image.fromarray(blurred.astype(np.uint8)).save(output_path)

    return f"Blurred image saved to {output_path}"
