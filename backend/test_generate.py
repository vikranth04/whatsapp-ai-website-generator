from app.ai.processor import extract_website_requirements
from app.generator.site_generator import generate_complete_site

if __name__ == "__main__":
    try:
        req = extract_website_requirements("I need a sleek, modern landing page for my new coffee shop called 'Brew & Byte'.")
        print("Extraction successful:", req.business_name)
        generate_complete_site(req)
        print("Generation successful")
    except Exception as e:
        print(f"Error occurred: {e}")
        import traceback
        traceback.print_exc()
