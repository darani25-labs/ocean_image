import cv2
import numpy as np
import matplotlib.pyplot as plt

def apply_gamma_correction(image, gamma=1.0):
    """
    Apply gamma correction to brighten or darken an image.
    
    Parameters:
    - image: Input image (numpy array)
    - gamma: Gamma value (>1 brightens, <1 darkens, =1 no change)
    
    Returns:
    - Gamma corrected image
    """
    # Build a lookup table mapping pixel values [0, 255] to adjusted gamma values
    inv_gamma = 1.0 / gamma
    table = np.array([((i / 255.0) ** inv_gamma) * 255 
                      for i in np.arange(0, 256)]).astype("uint8")
    
    # Apply gamma correction using the lookup table
    return cv2.LUT(image, table)


def brighten_ocean_image(image_path, gamma_values=[1.3, 1.8, 2.2], output_path='output/ocean_brightened.jpg'):
    """
    Brighten a dark ocean image using gamma correction.
    
    Parameters:
    - image_path: Path to the dark ocean image
    - gamma_values: List of gamma values to try (default: [1.3, 1.8, 2.2])
    - output_path: Path to save the best enhanced image
    """
    
    # Load the image
    img = cv2.imread(image_path)
    
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return
    
    # Convert BGR to RGB for display
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Apply different gamma corrections
    corrected_images = []
    for gamma in gamma_values:
        corrected = apply_gamma_correction(img, gamma)
        corrected_rgb = cv2.cvtColor(corrected, cv2.COLOR_BGR2RGB)
        corrected_images.append((gamma, corrected, corrected_rgb))
    
    # Save the middle gamma value result (usually best balance)
    best_gamma_idx = len(gamma_values) // 2
    cv2.imwrite(output_path, corrected_images[best_gamma_idx][1])
    print(f"Enhanced ocean image saved to: {output_path}")
    print(f"Used gamma value: {corrected_images[best_gamma_idx][0]}")
    
    # Display results
    num_images = len(gamma_values) + 1
    plt.figure(figsize=(18, 6))
    
    # Original image
    plt.subplot(1, num_images, 1)
    plt.imshow(img_rgb)
    plt.title('Original Dark Ocean Image')
    plt.axis('off')
    
    # Corrected images
    for idx, (gamma, corrected_bgr, corrected_rgb) in enumerate(corrected_images, start=2):
        plt.subplot(1, num_images, idx)
        plt.imshow(corrected_rgb)
        plt.title(f'Gamma = {gamma}')
        plt.axis('off')
    
    plt.tight_layout()
    plt.show()
    
    # Display detailed analysis
    plt.figure(figsize=(16, 10))
    
    # Original image
    plt.subplot(2, 3, 1)
    plt.imshow(img_rgb)
    plt.title('Original Dark Ocean')
    plt.axis('off')
    
    # Best corrected image
    best_corrected = corrected_images[best_gamma_idx][2]
    plt.subplot(2, 3, 2)
    plt.imshow(best_corrected)
    plt.title(f'Enhanced (γ={corrected_images[best_gamma_idx][0]})')
    plt.axis('off')
    
    # Side-by-side comparison
    plt.subplot(2, 3, 3)
    comparison = np.hstack([img_rgb, best_corrected])
    plt.imshow(comparison)
    plt.title('Before vs After')
    plt.axis('off')
    
    # Original histogram
    plt.subplot(2, 3, 4)
    for i, color in enumerate(['r', 'g', 'b']):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        plt.plot(hist, color=color, alpha=0.7, label=f'{color.upper()} channel')
    plt.title('Original Histogram (RGB Channels)')
    plt.xlabel('Pixel Intensity')
    plt.ylabel('Frequency')
    plt.legend()
    plt.grid(alpha=0.3)
    
    # Corrected histogram
    plt.subplot(2, 3, 5)
    best_corrected_bgr = corrected_images[best_gamma_idx][1]
    for i, color in enumerate(['r', 'g', 'b']):
        hist = cv2.calcHist([best_corrected_bgr], [i], None, [256], [0, 256])
        plt.plot(hist, color=color, alpha=0.7, label=f'{color.upper()} channel')
    plt.title(f'Enhanced Histogram (γ={corrected_images[best_gamma_idx][0]})')
    plt.xlabel('Pixel Intensity')
    plt.ylabel('Frequency')
    plt.legend()
    plt.grid(alpha=0.3)
    
    # Brightness analysis
    plt.subplot(2, 3, 6)
    original_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    enhanced_gray = cv2.cvtColor(best_corrected_bgr, cv2.COLOR_BGR2GRAY)
    
    original_mean = np.mean(original_gray)
    enhanced_mean = np.mean(enhanced_gray)
    
    bars = plt.bar(['Original', 'Enhanced'], [original_mean, enhanced_mean], 
                   color=['#1e3a8a', '#3b82f6'], alpha=0.7)
    plt.ylabel('Average Brightness')
    plt.title('Brightness Improvement')
    plt.ylim(0, 255)
    
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom')
    
    plt.tight_layout()
    plt.show()
    
    return corrected_images[best_gamma_idx][1]


def custom_gamma_correction(image_path, custom_gamma, output_path='output/ocean_custom.jpg'):
    """
    Apply custom gamma correction value to ocean image.
    
    Parameters:
    - image_path: Path to the ocean image
    - custom_gamma: Your chosen gamma value
    - output_path: Path to save the result
    """
    
    img = cv2.imread(image_path)
    
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return
    
    # Apply gamma correction
    corrected = apply_gamma_correction(img, custom_gamma)
    
    # Save result
    cv2.imwrite(output_path, corrected)
    print(f"Custom gamma corrected ocean image saved to: {output_path}")
    print(f"Gamma value used: {custom_gamma}")
    
    # Display comparison
    plt.figure(figsize=(14, 6))
    
    plt.subplot(1, 2, 1)
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title('Original Ocean')
    plt.axis('off')
    
    plt.subplot(1, 2, 2)
    plt.imshow(cv2.cvtColor(corrected, cv2.COLOR_BGR2RGB))
    plt.title(f'Gamma Corrected (γ={custom_gamma})')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()
    
    return corrected


# Example usage
if __name__ == "__main__":
    # Replace with your ocean image path
    image_path = "images/ocean.jpg"
    
    print("Brightening dark ocean image using gamma correction...")
    print("=" * 60)
    
    # Method 1: Try multiple gamma values optimized for ocean scenes
    enhanced_image = brighten_ocean_image(
        image_path, 
        gamma_values=[1.3, 1.8, 2.2],
        output_path='output/ocean_brightened.jpg'
    )
    
    # Method 2: Use custom gamma value (uncomment to use)
    # custom_gamma_correction(image_path, custom_gamma=1.8, output_path='output/ocean_custom.jpg')
    
    print("\n" + "=" * 60)
    print("Gamma correction applied successfully!")
    print("The enhanced image reveals hidden ocean details and colors.")
    print("\nTip: Gamma values for ocean photography:")
    print("  - γ = 1.3-1.5: Subtle brightening (overcast day shots)")
    print("  - γ = 1.8-2.0: Moderate brightening (twilight/dusk ocean)")
    print("  - γ = 2.2-2.5: Strong brightening (deep water/night shots)")
    print("  - Higher values preserve blue tones better in ocean scenes")