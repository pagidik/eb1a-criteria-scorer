# -*- coding: utf-8 -*-
"""
EB-1A Criteria Auto-Scorer
Paste your CV -> get scored on all 10 EB-1A criteria with gaps highlighted
"""

import os
import sys
import json
import re
from flask import Flask, request, jsonify, send_from_directory
import anthropic

# Force UTF-8 output on Windows
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

app = Flask(__name__, static_folder=".", static_url_path="")

# EB-1A criteria descriptions
CRITERIA = [
    {
        "id": 1,
        "code": "awards",
        "title": "Awards & Prizes",
        "description": "Receipt of lesser nationally or internationally recognized prizes or awards for excellence in the field",
        "examples": ["Nobel Prize, Pulitzer, national/international competitions, fellowships, grants from prestigious organizations"],
        "keywords": ["award", "prize", "honor", "recognition", "winner", "recipient", "fellowship", "grant"],
    },
    {
        "id": 2,
        "code": "memberships",
        "title": "Selective Memberships",
        "description": "Membership in associations requiring outstanding achievement of their members",
        "examples": ["IEEE Senior/Fellow, ACM Fellow, National Academy of Sciences, professional societies with selective criteria"],
        "keywords": ["member", "fellow", "society", "association", "IEEE", "ACM", "academy", "elected"],
    },
    {
        "id": 3,
        "code": "press",
        "title": "Published Media Coverage",
        "description": "Published material about you in professional publications, major trade, or other major media",
        "examples": ["News articles about your work, interviews in major publications, profile pieces, press coverage"],
        "keywords": ["featured", "press", "interview", "article about", "coverage", "profile", "media"],
    },
    {
        "id": 4,
        "code": "judging",
        "title": "Judging Others' Work",
        "description": "Participation as a judge of the work of others in the same or allied field",
        "examples": ["Paper reviewer, grant reviewer, competition judge, editorial board, PhD committee member"],
        "keywords": ["reviewer", "review", "judge", "committee", "editorial", "peer review", "evaluate", "NeurIPS", "ICLR", "CVPR"],
    },
    {
        "id": 5,
        "code": "contributions",
        "title": "Original Contributions",
        "description": "Original scientific, scholarly, artistic, or business-related contributions of major significance",
        "examples": ["Inventions, patents, algorithms, methods, systems widely adopted by others"],
        "keywords": ["patent", "invention", "novel", "first", "pioneered", "developed", "created", "open source", "framework"],
    },
    {
        "id": 6,
        "code": "scholarly",
        "title": "Scholarly Articles",
        "description": "Authorship of scholarly articles in professional journals or major media",
        "examples": ["Peer-reviewed papers, conference proceedings, journal articles"],
        "keywords": ["published", "paper", "journal", "conference", "arxiv", "proceedings", "author", "co-author"],
    },
    {
        "id": 7,
        "code": "exhibitions",
        "title": "Artistic Exhibitions",
        "description": "Display of work at artistic exhibitions or showcases",
        "examples": ["Art shows, design exhibitions, product showcases, speaking at major conferences"],
        "keywords": ["exhibition", "showcase", "display", "gallery", "speaker", "keynote", "presented at"],
    },
    {
        "id": 8,
        "code": "critical_role",
        "title": "Critical/Leading Role",
        "description": "A leading or critical role in distinguished organizations",
        "examples": ["Director, VP, lead engineer at Fortune 500, top universities, or renowned organizations"],
        "keywords": ["lead", "director", "head", "VP", "chief", "principal", "senior", "manager", "founded", "co-founded"],
    },
    {
        "id": 9,
        "code": "salary",
        "title": "High Salary/Remuneration",
        "description": "Command of a high salary or remuneration compared to others in the field",
        "examples": ["Salary in top 10% for field, equity compensation, consulting fees"],
        "keywords": ["salary", "compensation", "equity", "stock", "RSU", "bonus", "income", "revenue"],
    },
    {
        "id": 10,
        "code": "commercial",
        "title": "Commercial Success",
        "description": "Commercial successes in the performing arts",
        "examples": ["Box office, record sales, streaming numbers, book sales (mostly for arts, but products too)"],
        "keywords": ["revenue", "sales", "users", "downloads", "commercial", "profit", "customers", "ARR"],
    },
]

def build_prompt(cv_text: str) -> str:
    criteria_text = "\n".join([
        f"CRITERIA {c['id']}: {c['title']}\n"
        f"  Definition: {c['description']}\n"
        f"  Examples: {', '.join(c['examples'])}"
        for c in CRITERIA
    ])
    
    return f"""You are an expert immigration attorney specializing in EB-1A "Extraordinary Ability" green card petitions. 
Your job is to analyze a CV/resume and score it against all 10 USCIS EB-1A criteria.

EB-1A CRITERIA:
{criteria_text}

SCORING RULES:
- Score each criteria 0-10 (0=no evidence, 5=some evidence, 10=strong evidence)
- You need at least 3 criteria with strong scores (7+) to have a competitive case
- Be HONEST and SPECIFIC — cite exact CV elements that qualify or gaps that need filling
- For each criteria, list specific evidence FROM THE CV and gaps/recommendations

CV TEXT:
---
{cv_text}
---

Respond with ONLY valid JSON in exactly this structure:
{{
  "overall_assessment": "2-3 sentence executive summary of their EB-1A chances",
  "strong_criteria_count": <number of criteria scoring 7+>,
  "case_strength": "strong" | "moderate" | "needs_work",
  "criteria": [
    {{
      "id": 1,
      "code": "awards",
      "title": "Awards & Prizes",
      "score": <0-10>,
      "evidence": ["specific item from CV that qualifies", "another item"],
      "gaps": ["what's missing", "how to strengthen"],
      "verdict": "one sentence assessment"
    }}
    // ... all 10 criteria
  ],
  "top_3_priorities": ["Most impactful action to take", "Second priority", "Third priority"],
  "ready_to_file": <true|false>
}}"""

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

def get_api_key_from_env():
    """Try to find Anthropic API key from environment or config files."""
    # 1. Direct env var
    key = os.environ.get("ANTHROPIC_API_KEY", "")
    if key:
        return key
    # 2. Common .env files
    for env_path in [".env", os.path.expanduser("~/.env"), os.path.expanduser("~/clawd/.env")]:
        if os.path.exists(env_path):
            with open(env_path) as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("ANTHROPIC_API_KEY="):
                        return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


@app.route("/api/score", methods=["POST"])
def score():
    data = request.get_json()
    cv_text = data.get("cv_text", "").strip()
    # API key can be passed from the UI or from environment
    api_key = data.get("api_key", "").strip() or get_api_key_from_env()
    
    if not cv_text:
        return jsonify({"error": "No CV text provided"}), 400
    
    if len(cv_text) < 100:
        return jsonify({"error": "CV text too short. Please paste your full CV."}), 400
    
    if not api_key:
        return jsonify({"error": "No Anthropic API key. Enter your key in the settings panel above."}), 400
    
    client = anthropic.Anthropic(api_key=api_key)
    
    try:
        message = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=4000,
            messages=[
                {"role": "user", "content": build_prompt(cv_text)}
            ]
        )
        
        response_text = message.content[0].text.strip()
        
        # Parse JSON
        # Sometimes Claude wraps in markdown code blocks
        if response_text.startswith("```"):
            response_text = re.sub(r"```(?:json)?\n?", "", response_text).strip()
        
        result = json.loads(response_text)
        return jsonify(result)
        
    except json.JSONDecodeError as e:
        return jsonify({"error": f"Failed to parse AI response: {str(e)}"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/criteria", methods=["GET"])
def get_criteria():
    return jsonify(CRITERIA)

if __name__ == "__main__":
    print("[OK] EB-1A Scorer running at http://localhost:5050")
    app.run(debug=True, port=5050)
