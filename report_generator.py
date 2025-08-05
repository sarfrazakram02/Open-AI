import openai

def generate_report(seo, accessibility, speed, api_key):
    client = openai.OpenAI(api_key=api_key)
    prompt = f"""
    Website Audit Report:
    SEO:
    Title: {seo['title']}
    Meta Description: {seo['meta_description']}
    H1: {seo['h1']}
    Accessibility:
    Images missing alt: {accessibility['missing_alt_images']}
    Total images: {accessibility['total_images']}
    Speed:
    Status Code: {speed['status_code']}
    Load Time: {speed['load_time']} seconds
    """
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    summary = response.choices[0].message.content
    return summary
