from PIL import Image
import os

def divide_image_into_squares(image_path, n, output_dir):
    # Load the image
    img = Image.open(image_path)
    width, height = img.size

    # Calculate size of each square
    square_width = width // n
    square_height = height // n

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Loop through each square
    for row in range(n):
        for col in range(n):
            left = col * square_width
            upper = row * square_height
            right = left + square_width
            lower = upper + square_height

            # Crop the image
            box = (left, upper, right, lower)
            piece = img.crop(box)

            # Save the piece
            filename = os.path.join(output_dir, f"piece_{row}_{col}.png")
            piece.save(filename)

# Example usage:
# divide_image_into_squares('path_to_image.jpg', 4, 'output_directory')
