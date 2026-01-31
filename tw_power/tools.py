import requests
import json
from typing import Dict, Any, List

def _fetch_json(url: str) -> Dict[str, Any]:
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def get_power_status() -> str:
    """
    Get the current Taiwan power consumption, operating reserve, and usage status.
    
    Returns:
        JSON string containing timestamp, current load (MW), reserve margin (%), and light color status.
    """
    url = "https://www.taipower.com.tw/d006/loadGraph/loadGraph/data/load_measure.json"
    data = _fetch_json(url)
    
    if "error" in data:
        return json.dumps(data)
    
    # Taipower JSON structure usually looks like:
    # {"records": [{"curr_load": "...", "reserve_margin": "..."}]} or similar flat structure.
    # Note: Structure changes occasionally, so we return the raw relevant keys if possible.
    # Based on common known structure, it might be a direct object or list.
    
    return json.dumps(data, ensure_ascii=False)

def get_generation_mix() -> str:
    """
    Get the current breakdown of power generation by source (Nuclear, Coal, Gas, Solar, Wind, etc.).
    
    Returns:
        JSON string with details on each generation type and its contribution in MW.
    """
    url = "https://www.taipower.com.tw/d006/loadGraph/loadGraph/data/gen_mary_dept.json"
    data = _fetch_json(url)
    
    if "error" in data:
        return json.dumps(data)
        
    return json.dumps(data, ensure_ascii=False)

def explain_light_color(color_code: str) -> str:
    """
    Explain what the Taipower supply status light color means.
    
    Args:
        color_code: The color code (Green, Yellow, Orange, Red).
        
    Returns:
        Description of the supply status.
    """
    mapping = {
        "Green": "供電充裕 (Operating Reserve > 10%) - Stable supply.",
        "Yellow": "供電吃緊 (Operating Reserve 6-10%) - Supply is tight.",
        "Orange": "供電警戒 (Operating Reserve < 6%) - Alert, system under stress.",
        "Red": "限電警戒 (Operating Reserve < 900MW) - Emergency, rolling blackouts possible."
    }
    # Normalize input
    for key in mapping:
        if key.lower() in color_code.lower():
            return mapping[key]
            
    return "Unknown status color."
