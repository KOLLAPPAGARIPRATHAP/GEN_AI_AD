# helpers/story_generator.py
def image_to_text(client, model, base64_image, prompt="Describe this product image."):
    """Convert an image into a description using Groq Vision model."""
    response = client.chat.completions.create(
        model=model,
        messages=[{
            "role": "user",
            "content": [
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                },
                {"type": "text", "text": prompt}
            ]
        }]
    )
    return response.choices[0].message.content


def generate_ad_copy(client, model, image_description, style="modern", target_len=120):
    """
    Generate a single advertisement copy from one image description.
    Ad copy = Headline + 2–3 lines body + Call To Action.
    """
    prompt = (
        f"You are a professional ad copywriter.\n"
        f"Write a short, punchy advertisement for the following product description:\n\n"
        f"{image_description}\n\n"
        f"Guidelines:\n"
        f"- Headline must be catchy (max 10 words).\n"
        f"- Body should be {target_len} words max, engaging and persuasive.\n"
        f"- Include a clear Call To Action (CTA).\n"
        f"- Style: {style}."
    )

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()


def batch_generate_ad_copies(client, model, image_descriptions, style="modern"):
    """Generate ad copy for a batch of images (list of descriptions)."""
    ad_copies = []
    for desc in image_descriptions:
        ad_copy = generate_ad_copy(client, model, desc, style)
        ad_copies.append(ad_copy)
    return ad_copies
