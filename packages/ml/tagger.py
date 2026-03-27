import os
import base64
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

with open("Room 3.jpg", "rb") as image_file:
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

print(response.choices[0].message.content)