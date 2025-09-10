import requests
import os
from urllib.parse import urlparse

def fetch_images(urls):
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        try:
            print(f"\nFetching: {url}")

            # Fetch headers first (HEAD request)
            head_response = requests.head(url, timeout=10)
            content_type = head_response.headers.get("Content-Type", "")
            content_length = head_response.headers.get("Content-Length", None)

            # Check if it's an image
            if not content_type.startswith("image/"):
                print(f"✗ Skipped: Not an image ({content_type})")
                continue

            # Check file size (e.g., limit to 10MB)
            if content_length and int(content_length) > 10 * 1024 * 1024:
                print("✗ Skipped: File too large (>10MB)")
                continue

            # Get the actual image
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            # Extract filename from URL
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)

            if not filename:
                filename = "downloaded_image.jpg"

            filepath = os.path.join("Fetched_Images", filename)

            # Prevent duplicates
            if os.path.exists(filepath):
                print(f"⚠ Skipped: {filename} already exists")
                continue

            # Save image
            with open(filepath, 'wb') as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error: {e}")
        except Exception as e:
            print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # User enters multiple URLs separated by commas
    urls = input("Please enter image URLs (separate with commas): ").split(",")
    urls = [u.strip() for u in urls if u.strip()]  # clean spaces

    fetch_images(urls)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
