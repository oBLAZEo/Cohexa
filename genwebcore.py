import base64
from google import genai
from google.genai import types
import os
import json
import subprocess
import sys
import requests
import random
from bs4 import BeautifulSoup
import re


# ========================================
# Configuration: API and Endpoints
# ========================================

API_KEY = '4gn5aSjU7xtTTUQBZVGlpUwh404J59ZpJqaHWCjU9Dp0auP87aul0Rxb'  # Replace with your API key
PHOTO_BASE_URL = "https://api.pexels.com/v1/search"
VIDEO_BASE_URL = "https://api.pexels.com/videos/search"

# ========================================
# API Search Functionality
# ========================================

def search_media(query, media_type="photos", orientation="landscape", per_page=10):
    """
    Searches for photos or videos on Pexels based on the query and orientation.
    For photos, the "orientation" parameter helps filter the results.
    For videos, the parameter is passed as well.
    """
    headers = {"Authorization": API_KEY}
    params = {"query": query, "per_page": per_page}
    
    if media_type == "photos":
        params["orientation"] = orientation
        url = PHOTO_BASE_URL
    else:  # videos
        params["orientation"] = orientation  # Might be ignored but is included for consistency.
        url = VIDEO_BASE_URL

    response = requests.get(url, headers=headers, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} for query '{query}'. Response: {response.text}")
        return None

def extract_query_and_orientation(text):
    """
    From a string (typically the alt text), extract the search query and orientation.
    For example, "Spring Rolls dish square" yields:
      query: "Spring Rolls dish"
      orientation: "square"
    If no orientation keyword (portrait/landscape/square) is found, defaults to "landscape".
    """
    orientations = ["portrait", "landscape", "square"]
    found_orientation = None
    query_words = []
    
    for word in text.split():
        if word.lower() in orientations:
            found_orientation = word.lower()
        else:
            query_words.append(word)
    
    if not found_orientation:
        found_orientation = "landscape"
        
    query = " ".join(query_words).strip() or text
    return query, found_orientation

def pick_random_image(photos):
    """
    Randomly selects one photo from the list, then randomly chooses one available resolution.
    """
    if not photos:
        return None
    photo = random.choice(photos)
    if 'src' in photo:
        src_values = list(photo['src'].values())
        return random.choice(src_values) if src_values else None
    return None

def pick_random_video_file(videos):
    """
    Randomly selects one video from the list and then randomly picks one of its file links.
    """
    if not videos:
        return None
    video = random.choice(videos)
    video_files = video.get('video_files', [])
    if video_files:
        chosen_video = random.choice(video_files)
        return chosen_video.get('link')
    return None

# ========================================
# File Download Functionality
# ========================================

def download_file(url, target_path):
    """
    Downloads content from the given URL and saves it to target_path.
    Creates the destination directory if it doesn't already exist.
    """
    try:
        response = requests.get(url, stream=True)
        target_path = os.path.abspath(target_path)
        print(url)
        print(target_path)
        if response.status_code == 200:
            os.makedirs(os.path.dirname(target_path), exist_ok=True)
            with open(target_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            print(f"Downloaded: {target_path}")
            return True
        else:
            print(f"Failed to download file from {url} (Status code: {response.status_code})")
            return False
    except Exception as e:
        print(f"Exception occurred while downloading {url}: {e}")
        return False

# ========================================
# Main Processing Function (No Return)
# ========================================

def process_source_for_media(source_content, base_dir):
    """
    Processes the provided source content (typically HTML template/content embedded in your Python
    source code that creates file/folder structure) to find media tags with placeholders.
    
    For each media tag that contains "placeholder" in its src attribute, this function:
    - Extracts the search query and orientation from the alt text.
    - Searches for media (photo or video) using the Pexels API.
    - Randomly selects one media link.
    - Downloads the media file to the local filesystem, saving it under base_dir with the relative file path.
    
    No value is returned; all downloads are performed as a side effect.
    """
    # Use BeautifulSoup to parse the content.
    soup = BeautifulSoup(source_content, 'html.parser')
    
    # Process image tags.
    for img in soup.find_all('img'):
        src = img.get('src', '')
        #if "placeholder" in src.lower():
        alt_text = img.get('alt', '')
        query, orientation = extract_query_and_orientation(alt_text)
        media_data = search_media(query, media_type="photos", orientation=orientation, per_page=10)
        if media_data and media_data.get('photos'):
            media_url = pick_random_image(media_data['photos'])
            if media_url:
                # Save under base_dir by joining with the relative file path.
                target_path = os.path.join(base_dir, src)
                target_path = os.path.abspath(target_path)
                download_file(media_url, target_path)
            else:
                print(f"No suitable image found for query: '{query}'.")
        else:
            print(f"No photo results for query: '{query}'.")
    
    # Process video tags.
    for video in soup.find_all('video'):
        src = video.get('src', '')
        #if "placeholder" in src.lower():
        alt_text = video.get('alt', '')
        query, orientation = extract_query_and_orientation(alt_text)
        media_data = search_media(query, media_type="videos", orientation=orientation, per_page=10)
        if media_data and media_data.get('videos'):
            media_url = pick_random_video_file(media_data['videos'])
            if media_url:
                target_path = os.path.join(base_dir, src)
                target_path = os.path.abspath(target_path)
                download_file(media_url, target_path)
            else:
                print(f"No suitable video found for query: '{query}'.")
        else:
            print(f"No video results for query: '{query}'.")

# ========================================
# Example Usage
# ========================================

# Process the source content and download files to the folder structure under base_dir.
#process_source_for_media(source_content, base_dir)



"""
________________________________-----------------------------
______________________________________-------------

"""

idea_template = ""
output = ""
key = "AIzaSyBIOrJ6eSufGREPgNYWNslpuBDBRxgup7o"

def think_idea(idea):
    print("\nTHINKING>>>\n")
    global idea_template
    idea_template = ""
    client = genai.Client(api_key=key)
    model = "gemini-2.5-flash-preview-04-17"
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=idea)],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        response_mime_type="text/plain",
        system_instruction=[
            types.Part.from_text(text=(
"""You are a smart AI Agent Software Engineer(Front-end Developer), who will create the entire file-folder structure, the file contents and a step by step guide to how to integrate them together and implement them. Remember do not give incomplete responses."""
            )),
        ],
    )
    for chunk in client.models.generate_content_stream(
        model=model, contents=contents, config=generate_content_config
    ):
        print(chunk.text)
        idea_template += chunk.text

def generate_output():
    print("\nGENERATING>>>\n")
    global idea_template, output
    output = ""
    client = genai.Client(api_key=key)
    model = "gemini-2.5-flash-preview-04-17"
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=idea_template)],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=genai.types.Schema(
            type=genai.types.Type.OBJECT,
            required=["script_structure", "script_requirements", "guidelines"],
            properties={
                "script_structure": genai.types.Schema(
                    type=genai.types.Type.STRING,
                ),
                "script_requirements": genai.types.Schema(
                    type=genai.types.Type.STRING,
                ),
                "guidelines": genai.types.Schema(
                    type=genai.types.Type.STRING,
                ),
            },
        ),
        system_instruction=[
            types.Part.from_text(text=(
                """You are a smart AI Agent Software Engineer(Front-end Developer), who will create the entire file-folder structure, the file contents according to the detailed step by step guide provided. You will create all-in-one executable Python code in two parts:
                - (1) The code in \"script_structure\" will generate the files and directories.
                - (2) the code in \"script_requirements\" will install any necessary packages if there are any otherwise use a print statement
                - (3) The guidelines must be provided in the \"guidelines\" field
                When providing <alt> text, for media, include the portrait, landscape, square keyword with respective <alt> text.
                Remember do not give incomplete responses."""
                
            )),
        ],
    )
    for chunk in client.models.generate_content_stream(
        model=model, contents=contents, config=generate_content_config
    ):
        print(chunk.text)
        output += chunk.text

def save_and_execute_file(filename, code):
    # Add UTF-8 encoding declaration to the code
    code_with_encoding = "# coding: utf-8\n" + code

    # Save the code to a file with UTF-8 encoding
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(code_with_encoding)
        print(f"Saved code with UTF-8 encoding to {filename}. Now executing it...")
        # Execute the file with UTF-8 encoding for stdout/stderr
        result = subprocess.run(
            ["python", filename],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )
        print("Stdout:", result.stdout)
        print("Stderr:", result.stderr)
    except FileNotFoundError:
        print(f"Error: File not found at {filename}")
    except subprocess.CalledProcessError as e:
        print(f"Error executing {filename}: {e}")
        print(f"Stderr: {e.stderr}")
    except Exception as e:
        print(f"An error occurred: {e}")

# To run this code you need to install the following dependencies:
# pip install google-genai




def generate_base_dir(structure_code):
    client = genai.Client(api_key=key)

    model = "gemini-2.0-flash-lite"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=structure_code),
            ],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=genai.types.Schema(
            type = genai.types.Type.OBJECT,
            required = ["base_dir"],
            properties = {
                "base_dir": genai.types.Schema(
                    type = genai.types.Type.STRING,
                ),
            },
        ),
        system_instruction=[
            types.Part.from_text(text="""You will receive contents of a python executable file, which contains python code that creates file-folder structure and it's respective code for static web pages like html, css, js, etc. You will only return the base directory or the root folder, after analyzing the code in the 'base_dir' field."""),
        ],
    )
    response=""
    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        response+=chunk.text

    return response



def gen_code(input_idea):
    global output
    idea=input_idea
    #idea = ("create a simple flask website with sql alchemy for to-do list.")
    think_idea(idea)
    generate_output()
    
    try:
        output_dict = json.loads(output)
    except json.JSONDecodeError as e:
        print("Failed to decode the output as JSON:", e)
        return

    # Save and execute the requirements code (if any)
    script_requirements = output_dict.get("script_requirements")
    if script_requirements:
        requirements_file = "generated_requirements.py"
        save_and_execute_file(requirements_file, script_requirements)
    else:
        print("No script_requirements code found.")

    # Save and execute the structure code (if any)
    script_structure = output_dict.get("script_structure")
    if script_structure:
        structure_file = "generated_structure.py"
        save_and_execute_file(structure_file, script_structure)
    else:
        print("No script_structure code found.")

    # Save the guidelines to a text file
    guidelines = output_dict.get("guidelines")
    if guidelines:
        guidelines_file = "guidelines.txt"
        with open(guidelines_file, "w", encoding="utf-8") as f:
            f.write(guidelines)
        print(f"Guidelines saved to {guidelines_file}")
    else:
        print("No guidelines found.")

def main():
    prompt_gen=input("Enter Prompt.\n")
    gen_code(prompt_gen)
    str_code=""
    with open('generated_structure.py', 'r', encoding='utf-8') as f:
        str_code=f.read()
    #str_code=generate_one_file(one_code)
    try:
        print("DOWNLOADING MEDIA>>>>>")
        print("ANALYZING>>>")
        base_dir_value=generate_base_dir(str_code)
        base_dir_value=json.loads(base_dir_value)
        base_dir_value=base_dir_value.get("base_dir")
        print(base_dir_value)
        process_source_for_media(str_code, base_dir_value)
        print("DONE")
    except Exception as e:
        print("Download error")


if __name__ == "__main__" :
    main()
