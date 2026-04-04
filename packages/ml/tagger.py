import os
import base64
import csv
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_room_tags(image_path):
    with open(image_path, "rb") as image_file:
        image_data = base64.b64encode(image_file.read()).decode("utf-8")

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Look at this room photo. Return a list of style tags that apply to this room, choosing only from this list: mid-century modern, japandi, industrial, bohemian, coastal, maximalist, minimalist, scandinavian, art deco, farmhouse, transitional, contemporary, eclectic, wabi-sabi, mediterranean, french country, hollywood regency, southwestern, rustic, biophilic, preppy, grandmillennial, brutalist, organic modern, cottagecore, walnut, oak, rattan, linen, brass, marble, velvet, leather, pine, concrete, glass, ceramic, jute, bouclé, sheepskin, acrylic, bamboo, reclaimed wood, iron, travertine, terrazzo, wicker, chrome, wool, sisal, warm earth, cool neutral, jewel tone, monochrome, pastel, dark moody, warm white, sage green, terracotta, navy, blush, camel, burnt orange, forest green, cobalt, mustard yellow, dusty rose, charcoal, cream, rust, olive, slate blue, warm gray, black and white, cognac, tapered legs, boxy, low-profile, curved, angular, ornate, streamlined, hairpin legs, pedestal base, skirted, tufted, channel back, fluted, cane detail, ladder back, cabriole legs, waterfall edge, live edge, asymmetrical, modular, floating, sculptural, overstuffed, geometric, spindle legs. Only return tags as a comma separated list, nothing else."
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_data}"
                        }
                    }
                ]
            }
        ],
        max_tokens=200
    )

    tags = response.choices[0].message.content
    return tags


def extract_furniture_tags(image_path):
    with open(image_path, "rb") as image_file:
        image_data = base64.b64encode(image_file.read()).decode("utf-8")

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Look at this furniture photo. Return a list of style tags that apply to this piece, choosing only from this list: mid-century modern, japandi, industrial, bohemian, coastal, maximalist, minimalist, scandinavian, art deco, farmhouse, transitional, contemporary, eclectic, wabi-sabi, mediterranean, french country, hollywood regency, southwestern, rustic, biophilic, preppy, grandmillennial, brutalist, organic modern, cottagecore, walnut, oak, rattan, linen, brass, marble, velvet, leather, pine, concrete, glass, ceramic, jute, bouclé, sheepskin, acrylic, bamboo, reclaimed wood, iron, travertine, terrazzo, wicker, chrome, wool, sisal, warm earth, cool neutral, jewel tone, monochrome, pastel, dark moody, warm white, sage green, terracotta, navy, blush, camel, burnt orange, forest green, cobalt, mustard yellow, dusty rose, charcoal, cream, rust, olive, slate blue, warm gray, black and white, cognac, tapered legs, boxy, low-profile, curved, angular, ornate, streamlined, hairpin legs, pedestal base, skirted, tufted, channel back, fluted, cane detail, ladder back, cabriole legs, waterfall edge, live edge, asymmetrical, modular, floating, sculptural, overstuffed, geometric, spindle legs. Only return tags as a comma separated list, nothing else."
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_data}"
                        }
                    }
                ]
            }
        ],
        max_tokens=200
    )

    tags = response.choices[0].message.content
    return tags

furniture_folder = "furniture"
output_file = "furniture_tags.csv"

with open(output_file, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["filename", "tags"])

    for filename in os.listdir(furniture_folder):
        if filename.endswith(".jpg") or filename.endswith(".png") or filename.endswith(".webp"):
            image_path = os.path.join(furniture_folder, filename)
            print(f"Processing {filename}...")
            tags = extract_furniture_tags(image_path)
            writer.writerow([filename, tags])
            print(f"Tags: {tags}")

print("Done! Results saved to furniture_tags.csv")