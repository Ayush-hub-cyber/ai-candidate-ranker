import json
import csv

# 1. Core skills from the Job Description
required_skills = ["embeddings", "retrieval", "ml systems", "python", "machine learning"]

# 2. Setup the output CSV file
csv_file = open("submission.csv", "w", newline="", encoding="utf-8")
csv_writer = csv.writer(csv_file)
csv_writer.writerow(["candidate_id", "reasoning"]) 

top_candidates = []
print("Starting Engine: Filtering 100,000 candidates and dodging traps...")

# 3. Read the massive candidate file line by line
with open('candidates.jsonl', 'r', encoding='utf-8') as file:
    for line in file:
        candidate = json.loads(line)
        candidate_id = candidate.get("candidate_id", "Unknown")
        signals = candidate.get("redrob_signals", {})
        
        # --- PHASE 1: DODGE THE TRAPS ---
        # We use the 23 signals to catch fake or useless profiles
        
        # Rule 1: The Ghost (Must reply to messages)
        if signals.get("recruiter_response_rate", 0) < 0.2:
            continue
            
        # Rule 2: The Unavailable (Must be open to work)
        if signals.get("open_to_work_flag") == False:
            continue
            
        # Rule 3: The Fake Engineer (Must have some Github activity)
        if signals.get("github_activity_score", -1) == -1:
            continue

        # --- PHASE 2: SCORE THE REAL CANDIDATES ---
        profile_text = json.dumps(candidate).lower()
        score = 0
        matched_skills = []
        
        for skill in required_skills:
            if skill in profile_text:
                score += 1
                matched_skills.append(skill)
        
        # Give bonus points for a highly complete profile!
        profile_completeness = signals.get("profile_completeness_score", 0)
        final_score = score + (profile_completeness / 100)
        
        # If they have enough skills, add them to the leaderboard
        if score >= 2:
            reason = f"Strong fit. Matched skills: {', '.join(matched_skills)}. High response rate and Github activity verified."
            top_candidates.append({
                "id": candidate_id,
                "score": final_score,
                "reason": reason
            })

# 4. Sort and extract the Top 100
print("Sorting the leaderboard...")
top_candidates = sorted(top_candidates, key=lambda x: x["score"], reverse=True)
top_100 = top_candidates[:100]

# 5. Save to CSV
for cand in top_100:
    csv_writer.writerow([cand["id"], cand["reason"]])

csv_file.close()
print(f"Engine Complete! Successfully generated 'submission.csv' with the Top {len(top_100)} candidates.")