import httpx
import json

def test_parsing():
    url = "http://localhost:8000/api/parse"
    pdf_path = "test_data/resume.pdf"
    
    print(f"Sending {pdf_path} to {url} with a 5-minute timeout...")
    try:
        with open(pdf_path, "rb") as f:
            files = {"file": ("resume.pdf", f, "application/pdf")}
            # Set timeout to 300 seconds (5 minutes) for CPU inference
            response = httpx.post(url, files=files, timeout=300.0)
            
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Response JSON:")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"Error Response: {response.text}")
    except Exception as e:
        print(f"Failed to connect or parse: {e}")

if __name__ == "__main__":
    test_parsing()
