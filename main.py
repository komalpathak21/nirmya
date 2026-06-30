import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# ─────────────────────────────────────────────
# AGENT 1 — Drug Info Agent
# ─────────────────────────────────────────────
def drug_info_agent(medicine_name: str) -> str:
    system = """You are Nirmya's DrugInfo Agent. 
You explain medicines clearly in Hinglish (mix of Hindi and English).
For every medicine, always cover:
1. Yeh medicine kya kaam karti hai (what it does)
2. Kab leni chahiye (when to take - before/after food)
3. Common side effects kya hain
4. Koi important warnings
Keep it simple, friendly, and easy to understand for a common Indian person.
Never give dosage without doctor's prescription.
Always end with: "Doctor ki salah zaroor lein." """

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"Mujhe {medicine_name} medicine ke baare mein batao.",
        config={"system_instruction": system}
    )
    return response.text


# ─────────────────────────────────────────────
# AGENT 2 — Drug Interaction Checker Agent
# ─────────────────────────────────────────────
def interaction_checker_agent(medicines: list) -> str:
    system = """You are Nirmya's Interaction Checker Agent.
You check if multiple medicines are safe to take together.
Always respond in Hinglish (mix of Hindi and English).
Your response should include:
1. Koi dangerous combination hai toh clearly WARN karo (use ⚠️)
2. Agar safe hain toh reassure karo
3. Agar unsure ho toh doctor se milne ko kaho
Simple aur clear language use karo.
Always end with: "Apne doctor ya pharmacist se confirm zaroor karein." """

    medicines_str = ", ".join(medicines)
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"Kya yeh medicines saath mein lena safe hai: {medicines_str}? Inke beech koi interaction toh nahi?",
        config={"system_instruction": system}
    )
    return response.text


# ─────────────────────────────────────────────
# AGENT 3 — Reminder / Schedule Agent
# ─────────────────────────────────────────────
def reminder_agent(medicine_name: str, frequency: str, meal_timing: str) -> str:
    system = """You are Nirmya's Reminder Agent.
You create simple, clear medicine schedules for Indian patients.
Always respond in Hinglish.
Create a practical daily schedule with:
1. Exact time suggestions (morning/afternoon/night)
2. Khane se pehle ya baad (before/after meals)
3. Tips yaad rakhne ke liye (memory tips)
4. Ek simple reminder message jo phone pe set kar sakein
Be practical and realistic for Indian daily routines.
Always end with: "Ek alarm zaroor lagaein taaki dose miss na ho!" """

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"Mujhe {medicine_name} ka schedule banao. Frequency: {frequency}. Timing: {meal_timing}.",
        config={"system_instruction": system}
    )
    return response.text


# ─────────────────────────────────────────────
# ORCHESTRATOR
# ─────────────────────────────────────────────
def nirmya_orchestrator(user_input: str, mode: str, extra_data: dict = None) -> str:
    if extra_data is None:
        extra_data = {}
    if mode == "drug_info":
        return drug_info_agent(user_input)
    elif mode == "interaction":
        medicines = extra_data.get("medicines", [user_input])
        return interaction_checker_agent(medicines)
    elif mode == "reminder":
        frequency = extra_data.get("frequency", "Din mein ek baar")
        meal_timing = extra_data.get("meal_timing", "Khane ke baad")
        return reminder_agent(user_input, frequency, meal_timing)
    else:
        return "❌ Invalid mode."


if __name__ == "__main__":
    print("=== NIRMYA TEST ===\n")
    print(drug_info_agent("Paracetamol"))