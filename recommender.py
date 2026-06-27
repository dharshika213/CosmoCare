def get_recommendations(skin_type):

    if skin_type == "oily":
        return {
            "skincare": "Use gel cleanser, oil-free moisturizer",
            "makeup": "Use matte foundation",
            "diet": "Avoid fried food",
            "remedy": "Apply aloe vera"
        }

    elif skin_type == "dry":
        return {
            "skincare": "Use creamy cleanser, heavy moisturizer",
            "makeup": "Use hydrating products",
            "diet": "Eat nuts, drink milk",
            "remedy": "Apply honey"
        }

    else:
        return {
            "skincare": "Basic routine",
            "makeup": "Any product works",
            "diet": "Balanced diet",
            "remedy": "Use rose water"
        }