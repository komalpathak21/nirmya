import gradio as gr
from main import nirmya_orchestrator

def get_drug_info(medicine_name):
    if not medicine_name.strip():
        return "⚠️ Please medicine ka naam likhein."
    return nirmya_orchestrator(medicine_name.strip(), mode="drug_info")

def check_interactions(medicines_input):
    if not medicines_input.strip():
        return "⚠️ Please kam se kam 2 medicines likhein."
    medicines = [m.strip() for m in medicines_input.split(",") if m.strip()]
    if len(medicines) < 2:
        return "⚠️ Kam se kam 2 medicines likhein, comma se alag karke.\nExample: Paracetamol, Ibuprofen"
    return nirmya_orchestrator(medicines_input, mode="interaction", extra_data={"medicines": medicines})

def get_reminder(medicine_name, frequency, meal_timing):
    if not medicine_name.strip():
        return "⚠️ Please medicine ka naam likhein."
    return nirmya_orchestrator(medicine_name.strip(), mode="reminder", extra_data={"frequency": frequency, "meal_timing": meal_timing})

css = """
    .header-box {
        background: linear-gradient(135deg, #0d9488, #0891b2);
        padding: 28px 24px;
        border-radius: 16px;
        margin-bottom: 8px;
        text-align: center;
        color: white;
    }
    .header-box h1 { font-size: 2.2em; margin: 0; font-weight: 700; }
    .header-box p  { margin: 6px 0 0; opacity: 0.9; font-size: 1.05em; }
    .disclaimer {
        background: #fef3c7;
        border-left: 4px solid #f59e0b;
        padding: 12px 16px;
        border-radius: 8px;
        font-size: 0.9em;
        color: #92400e;
    }
    footer { display: none !important; }
"""

with gr.Blocks(title="Nirmya — AI Medicine Assistant", css=css) as demo:

    gr.HTML("""
        <div class="header-box">
            <h1>💊 Nirmya</h1>
            <p>Aapka AI Medicine Assistant — Samjho apni dawaiyan, Hinglish mein</p>
        </div>
    """)

    gr.HTML("""
        <div class="disclaimer">
            ⚠️ <strong>Disclaimer:</strong> Nirmya sirf educational information deta hai. 
            Yeh doctor ki jagah nahi le sakta. Koi bhi medicine lene se pehle apne doctor se zaroor milein.
        </div>
    """)

    gr.Markdown("---")

    with gr.Tabs():

        with gr.Tab("💊 Medicine Janiye"):
            gr.Markdown("### Kisi bhi medicine ke baare mein poochho")
            with gr.Row():
                with gr.Column(scale=1):
                    med_input = gr.Textbox(label="Medicine ka naam likhein", placeholder="Jaise: Paracetamol, Amoxicillin...")
                    info_btn = gr.Button("🔍 Jaankaari Lo", variant="primary", size="lg")
                with gr.Column(scale=2):
                    info_output = gr.Textbox(label="Nirmya ka Jawab", lines=12, interactive=False)
            info_btn.click(get_drug_info, inputs=med_input, outputs=info_output)

        with gr.Tab("⚠️ Interaction Check"):
            gr.Markdown("### Kya yeh medicines saath le sakte hain?")
            with gr.Row():
                with gr.Column(scale=1):
                    interact_input = gr.Textbox(label="Medicines likhein (comma se alag karein)", placeholder="Jaise: Paracetamol, Ibuprofen, Aspirin", lines=2)
                    interact_btn = gr.Button("🧪 Check Karo", variant="primary", size="lg")
                with gr.Column(scale=2):
                    interact_output = gr.Textbox(label="Nirmya ka Jawab", lines=12, interactive=False)
            interact_btn.click(check_interactions, inputs=interact_input, outputs=interact_output)

        with gr.Tab("⏰ Reminder Schedule"):
            gr.Markdown("### Apni medicine ka schedule banao")
            with gr.Row():
                with gr.Column(scale=1):
                    rem_medicine = gr.Textbox(label="Medicine ka naam", placeholder="Jaise: Metformin")
                    rem_frequency = gr.Dropdown(
                        label="Kitni baar leni hai?",
                        choices=["Din mein ek baar", "Din mein do baar", "Din mein teen baar", "Har 6 ghante mein", "Har 8 ghante mein", "Sirf zaroorat par"],
                        value="Din mein ek baar"
                    )
                    rem_meal = gr.Radio(
                        label="Khane se?",
                        choices=["Khane se pehle", "Khane ke saath", "Khane ke baad"],
                        value="Khane ke baad"
                    )
                    rem_btn = gr.Button("📅 Schedule Banao", variant="primary", size="lg")
                with gr.Column(scale=2):
                    rem_output = gr.Textbox(label="Aapka Schedule", lines=12, interactive=False)
            rem_btn.click(get_reminder, inputs=[rem_medicine, rem_frequency, rem_meal], outputs=rem_output)

    gr.Markdown("---")
    gr.HTML("""
        <p style="text-align:center; color:#6b7280; font-size:0.85em;">
            Made with ❤️ | Nirmya — Powered by Google Gemini | 
            <em>Kaggle 5-Day AI Agents Intensive 2026</em>
        </p>
    """)

demo.launch(share=True)