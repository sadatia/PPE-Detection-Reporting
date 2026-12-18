import cv2
import base64
import requests
import logging
import json
import numpy as np

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

class GemmaSafetyVerifier:
    """Second-stage multimodal verification using local Gemma 4 via Ollama."""

    def __init__(self, model_name="gemma4:e2b", host="http://localhost:11434"):
        self.model_name = model_name
        self.api_url = f"{host}/api/generate"
        self._test_connection()

    def _test_connection(self):
        try:
            resp = requests.get(self.api_url.replace("/api/generate", "/api/tags"), timeout=2.0)
            if resp.status_code == 200:
                logging.info(f"[*] Gemma 4 Verifier connected to Ollama ({self.model_name})")
            else:
                logging.warning("[!] Ollama responded with non-200 code. Check model availability.")
        except Exception as e:
            logging.warning(f"[!] Ollama not running or reachable at {self.api_url}: {e}")

    def verify_worker(self, frame, person_box, camera_name="Camera", reported_missing=None):
        """
        Uses Gemma 4 to analyze the worker crop and confirm if there is an actual safety violation.
        """
        px1, py1, px2, py2 = person_box
        h, w = frame.shape[:2]
        
        # Pad crop slightly to give Gemma 4 full context of head and footwear
        pad_w = int((px2 - px1) * 0.15)
        pad_h = int((py2 - py1) * 0.12)
        cx1, cy1 = max(0, px1 - pad_w), max(0, py1 - pad_h)
        cx2, cy2 = min(w, px2 + pad_w), min(h, py2 + pad_h)

        crop = frame[cy1:cy2, cx1:cx2]
        if crop.size == 0:
            return True, "Empty crop, passing default alert"

        # Encode image to base64
        _, buffer = cv2.imencode(".jpg", crop, [cv2.IMWRITE_JPEG_QUALITY, 85])
        img_b64 = base64.b64encode(buffer).decode("utf-8")

        prompt = f"""Analyze this construction worker image from {camera_name}.
We are checking safety compliance:
- Hard hat / Safety Helmet: Required (yellow, white, blue, red, or orange).
- Upper body: Must wear EITHER a high-vis safety vest (neon yellow, orange, reflective) OR an official red or blue company work shirt / uniform dress.
- Footwear: Safety boots (dark/yellow boots). If legs/feet are blocked by a barrier, gate, or ground clutter, mark boots as 'occluded_cannot_see'.
- reported_missing: {reported_missing}

Tasks:
1. Is a hard hat/helmet clearly visible on the head? (yes/no)
2. Is the worker wearing a high-vis vest OR an official red/blue company uniform/work dress? (yes/no)
3. Are safety boots visible, or are the feet occluded/hidden? (yes/no/occluded)
4. Is there a genuine, visible safety violation? (Answer false if wearing a red or blue company uniform shirt, or if feet are blocked/occluded).

Respond strictly in JSON format:
{{
  "has_helmet": true/false,
  "has_vest_or_uniform": true/false,
  "boots_visible": "yes" / "no" / "occluded",
  "is_real_violation": true/false,
  "reason": "Brief summary of reasoning"
}}"""

        try:
            payload = {
                "model": self.model_name,
                "prompt": prompt,
                "images": [img_b64],
                "stream": False,
                "think": False,
                "format": "json",
                "keep_alive": "15m",
                "options": {
                    "temperature": 0.0,
                    "num_predict": 120
                }
            }
            resp = requests.post(self.api_url, json=payload, timeout=30.0)
            if resp.status_code != 200:
                logging.error(f"[GemmaVerifier] Ollama returned status {resp.status_code}")
                return True, f"API error {resp.status_code}, defaulting to alert"

            data = resp.json()
            result_text = data.get("response", "{}")
            res = json.loads(result_text)

            is_real = res.get("is_real_violation", True)
            reason = res.get("reason", "No verification details returned")
            logging.info(f"[Gemma 4 Verification] {camera_name} -> is_real={is_real} | Reason: {reason}")
            return is_real, reason

        except Exception as e:
            logging.error(f"[GemmaVerifier] Exception during Ollama verification: {e}")
            return True, "Verification failed, defaulting to original alert"
