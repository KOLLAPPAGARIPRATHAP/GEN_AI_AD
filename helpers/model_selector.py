# helpers/model_selector.py

def needs_human_model(analysis: dict) -> bool:
    """
    Decide if an asset needs a human model.
    analysis: dict from image_utils.analyze_image
    """
    return not analysis.get("has_model", True)


def resolve_asset_mode(user_choice: str, analysis: dict) -> str:
    """
    Resolve final mode for ad generation.
    user_choice: "plain" | "with_model"
    analysis: dict
    """
    if needs_human_model(analysis):
        return user_choice or "with_model"
    return "plain"
