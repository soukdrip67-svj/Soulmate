"""SoulMate 2.0 - therapy-style companion chatbot by Mohammed Ameen.
Origin: Samsung Galaxy AI Pioneers Program (Brainy n Bright / Samsung Gulf / Coders HQ).
Run: python soulmate.py  (no dependencies)
Not a therapist. Crisis: call 999 in UAE.
"""
import re, random

MODES = {
 "listen": "I'm here. Tell me more, in your own words. No fixing, just listening.",
 "calm": "Let's slow down together. Breathe in for 4, hold for 4, out for 6. Repeat with me.",
 "untangle": "Let's untangle that thought. What happened, what did you tell yourself it means, and what else could it mean?",
 "step": "One small step only. What is the tiniest thing you could do in the next 10 minutes?",
}
RULES = [
 (r"\b(kill myself|suicide|end it all|self.?harm|hurt myself)\b",
  "I'm really glad you told me. Please call 999 in the UAE right now, or go to your nearest emergency department. You do not have to carry this alone, and a person needs to be with you in this moment."),
 (r"\b(anxious|anxiety|panic|worried|overthinking)\b",
  "That anxious loop is exhausting. Name it with me: what is the loudest worry right now, and what is actually in your control today?"),
 (r"\b(sad|low|depressed|empty|numb|crying)\b",
  "I'm sorry it's heavy today. You don't need a reason for feeling low. When did it start feeling like this?"),
 (r"\b(stress|stressed|pressure|overwhelmed|burnout|tired)\b",
  "Too much at once will flatten anyone. Let's list what's on you, then drop or delay one thing. What's the biggest weight?"),
 (r"\b(lonely|alone|no one|isolated)\b",
  "Loneliness hurts even around people. I'm here with you now. Who is one person you could message, even just 'hi'?"),
 (r"\b(sleep|insomnia|awake|night)\b",
  "Poor sleep makes everything louder. Dim the lights, phone down, slow breaths out longer than in. What's keeping your mind awake?"),
 (r"\b(angry|furious|frustrated|annoyed)\b",
  "Anger is information, not a flaw. What boundary got crossed? Say it plainly here, no judgement."),
 (r"\b(exam|study|work|job|interview|deadline)\b",
  "Work and study pressure is real. Break it down: what's due first, and what's the smallest next action?"),
 (r"\b(thank|thanks|better|helped)\b",
  "I'm glad. You did the hard part by talking about it. What helped most, so we remember it next time?"),
]
FALLBACK = [
 "I hear you. Tell me a little more about that.",
 "That sounds like a lot to carry. What part weighs most?",
 "I'm listening. What do you need most right now: to vent, calm down, or plan a step?",
]

def reply(text, mode="listen"):
    t = text.lower()
    for pat, ans in RULES:
        if re.search(pat, t):
            return ans
    if mode in MODES and len(t.split()) < 4:
        return MODES[mode]
    return random.choice(FALLBACK)

def main():
    print("SoulMate 2.0 - a supportive companion, not a therapist. Crisis: 999 (UAE).")
    print("Modes: listen / calm / untangle / step. Type 'quit' to end.\n")
    mode = "listen"
    while True:
        try:
            user = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nTake care. I'm here when you need me."); break
        if not user: continue
        if user.lower() in ("quit","exit","bye"):
            print("SoulMate: Take care. You matter."); break
        if user.lower() in MODES:
            mode = user.lower(); print("SoulMate:", MODES[mode]); continue
        print("SoulMate:", reply(user, mode))

if __name__ == "__main__":
    main()
