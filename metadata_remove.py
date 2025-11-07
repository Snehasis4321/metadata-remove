#!/usr/bin/env python3
"""
Script to remove metadata from image files.
Supports JPEG, PNG, and other common image formats.
"""

import os
import sys
from PIL import Image, PngImagePlugin
import piexif


def remove_jpeg_metadata(input_path, output_path):
    """Remove EXIF metadata from JPEG files using piexif."""
    try:
        # Load the image
        image = Image.open(input_path)
        
        # Check if the image has EXIF data
        if "exif" in image.info:
            # Remove EXIF data using piexif
            piexif.remove(input_path, output_path)
        else:
            # No EXIF data, just save the image
            image.save(output_path, "JPEG", quality=95)
            
        image.close()
        return True
    except Exception as e:
        print(f"Error removing metadata from JPEG: {e}")
        return False


def remove_png_metadata(input_path, output_path):
    """Remove metadata from PNG files."""
    try:
        # Load the image
        image = Image.open(input_path)
        
        # Save the image without metadata by not including pnginfo parameter
        image.save(output_path, "PNG")
        image.close()
        return True
    except Exception as e:
        print(f"Error removing metadata from PNG: {e}")
        return False


def remove_metadata(input_path, output_path=None):
    """Main function to remove metadata from an image file."""
    if not os.path.exists(input_path):
        print(f"Error: File '{input_path}' does not exist.")
        return False
        
    if output_path is None:
        # Create output filename by adding '_no_metadata' before extension
        name, ext = os.path.splitext(input_path)
        output_path = f"{name}_no_metadata{ext}"
    
    # Get the file extension
    _, ext = os.path.splitext(input_path)
    ext = ext.lower()
    
    # Handle different file types
    if ext in ['.jpg', '.jpeg']:
        return remove_jpeg_metadata(input_path, output_path)
    elif ext in ['.png']:
        return remove_png_metadata(input_path, output_path)
    elif ext in ['.tiff', '.tif']:
        # For TIFF files, save without metadata
        try:
            image = Image.open(input_path)
            image.save(output_path, "TIFF")
            image.close()
            return True
        except Exception as e:
            print(f"Error removing metadata from TIFF: {e}")
            return False
    elif ext in ['.gif']:
        # For GIF files, save without metadata
        try:
            image = Image.open(input_path)
            image.save(output_path, "GIF")
            image.close()
            return True
        except Exception as e:
            print(f"Error removing metadata from GIF: {e}")
            return False
    else:
        # For other formats, save without metadata
        try:
            image = Image.open(input_path)
            # Save without additional metadata
            image.save(output_path)
            image.close()
            return True
        except Exception as e:
            print(f"Error removing metadata from {ext} file: {e}")
            return False


def main():
    """Command line interface for the metadata removal script."""
    if len(sys.argv) < 2:
        print("Usage: python metadata_remove.py <input_image> [output_image]")
        print("If output_image is not specified, the script will create a new file with '_no_metadata' suffix.")
        return 1
    
    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    if remove_metadata(input_path, output_path):
        output_file = output_path if output_path else f"{os.path.splitext(input_path)[0]}_no_metadata{os.path.splitext(input_path)[1]}"
        print(f"Metadata successfully removed. Saved as: {output_file}")
        return 0
    else:
        print("Failed to remove metadata.")
        return 1


if __name__ == "__main__":
    sys.exit(main())