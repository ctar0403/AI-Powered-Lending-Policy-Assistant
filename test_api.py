import requests
import json
import os

BASE_URL = "http://localhost:8000/api"

def test_upload(file_path):
    """Test document upload endpoint"""
    print(f"\n{'='*50}")
    print("Testing /upload endpoint")
    print(f"{'='*50}")
    
    with open(file_path, 'rb') as f:
        files = {'file': (os.path.basename(file_path), f)}
        response = requests.post(f"{BASE_URL}/upload", files=files)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.json()

def test_ask(question):
    """Test question answering endpoint"""
    print(f"\n{'='*50}")
    print("Testing /ask endpoint")
    print(f"{'='*50}")
    
    payload = {"question": question}
    response = requests.post(
        f"{BASE_URL}/ask",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Question: {question}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.json()

if __name__ == "__main__":
    # Example usage
    print("AI-Powered Lending Policy Assistant - API Test Script")
    
    # Test 1: Upload a document
    # Replace with your actual file path
    file_path = "sample_policy.txt"
    
    if os.path.exists(file_path):
        test_upload(file_path)
    else:
        print(f"\nWarning: {file_path} not found. Skipping upload test.")
        print("Create a sample policy document to test upload.")
    
    # Test 2: Ask questions
    questions = [
        "Can a borrower with late payment apply again?",
        "What is the minimum credit score required?",
        "What are the eligibility criteria for a loan?"
    ]
    
    for question in questions:
        test_ask(question)
