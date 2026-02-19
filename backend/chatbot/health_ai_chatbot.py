# from transformers import pipeline

# class HealthAIChatbot:
#     def __init__(self):
#         print("🔹 Loading lightweight AI model...")
#         try:
#             # self.generator = pipeline("text-generation", model="distilgpt2")
#             self.generator = None

#             def load_model(self):
#                 if self.generator is None:
#                     self.generator = pipeline("text-generation", model="distilgpt2")

#         except Exception as e:
#             print("⚠️ Could not load AI model:", e)
#             self.generator = None

#     def get_reply(self, message: str) -> str:
#         """
#         Health chatbot: rule-based + AI fallback.
#         """
#         msg = message.lower().strip()
#         if not msg:
#             return "Please describe your health concern clearly."

#         # 🩺 Rule-based quick replies (instant & factual)
#         if "sugar" in msg or "diabetes" in msg:
#             return (
#                 "High blood sugar can be managed by reducing sweets and refined carbs, "
#                 "staying hydrated, and taking regular walks. Monitor your glucose levels "
#                 "and consult a doctor if it stays above normal."
#             )
#         elif "headache" in msg:
#             return (
#                 "Drink plenty of water and rest your eyes. "
#                 "If it’s a tension headache, gentle neck stretches may help. "
#                 "Seek medical help if pain persists or worsens."
#             )
#         elif "fever" in msg:
#             return (
#                 "Stay hydrated and get rest. "
#                 "Take paracetamol if advised and monitor your temperature. "
#                 "If it lasts more than 3 days, visit a doctor."
#             )
#         elif "stress" in msg:
#             return (
#                 "Try deep breathing, meditation, or short breaks from screens. "
#                 "A short walk or talking to a friend can also help reduce stress."
#             )
#         elif "cold" in msg or "cough" in msg:
#             return (
#                 "Drink warm fluids, take steam inhalation, and rest. "
#                 "If the cough is persistent or severe, visit a healthcare provider."
#             )
        
#         elif "low sugar" in msg or "hypoglycemia" in msg:
#             return (
#                 "Low blood sugar can cause dizziness or sweating. "
#                 "Have a small snack with natural sugar like fruit juice or glucose tablets. "
#                 "Always carry a quick sugar source if you’re diabetic."
#             )

#         elif "insulin" in msg:
#             return (
#                 "Insulin helps control blood sugar levels. "
#                 "Always take it as prescribed and store it properly in a cool place. "
#                 "Consult your doctor before changing your insulin dose."
#             )

#         elif "diet plan" in msg or "meal plan" in msg:
#             return (
#                 "A diabetic-friendly diet includes whole grains, vegetables, proteins, and limited sugars. "
#                 "Eat small, frequent meals and avoid skipping breakfast."
#             )

#         elif "fasting sugar" in msg:
#             return (
#                 "Normal fasting blood sugar is around 70–100 mg/dL. "
#                 "If it’s consistently higher, consult your doctor for medication or lifestyle changes."
#             )

#         elif "post meal sugar" in msg or "after eating" in msg:
#             return (
#                 "Post-meal sugar should ideally stay below 140 mg/dL. "
#                 "If it spikes higher, review your diet and portion sizes."
#             )

#         elif "hbA1c" in msg or "a1c" in msg:
#             return (
#                 "HbA1c shows your average blood sugar over 3 months. "
#                 "A healthy target for most people with diabetes is below 7%."
#             )

#         elif "fruits" in msg:
#             return (
#                 "Fruits like apples, berries, and papaya are good for diabetes. "
#                 "Avoid fruit juices and high-sugar fruits like mangoes and bananas in large amounts."
#             )

#         elif "walking" in msg or "exercise" in msg:
#             return (
#                 "Walking 30 minutes daily helps improve insulin sensitivity and control sugar. "
#                 "Stay consistent — even short walks after meals help."
#             )

#         elif "foot care" in msg:
#             return (
#                 "People with diabetes should check their feet daily for cuts or wounds. "
#                 "Keep feet clean, dry, and wear comfortable shoes to prevent infections."
#             )

#         elif "eye care" in msg or "vision" in msg:
#             return (
#                 "High sugar can affect eyesight. "
#                 "Get an eye check-up yearly and control sugar levels to prevent diabetic retinopathy."
#             )

#         elif "weight loss" in msg:
#             return (
#                 "Gradual weight loss through diet and exercise improves blood sugar control. "
#                 "Avoid crash diets — focus on steady, healthy habits."
#             )

#         elif "thirst" in msg or "urination" in msg:
#             return (
#                 "Frequent thirst or urination can be signs of high blood sugar. "
#                 "Stay hydrated and check your glucose levels regularly."
#             )

#         elif "stress and sugar" in msg:
#             return (
#                 "Stress can increase blood sugar by releasing hormones like cortisol. "
#                 "Practice relaxation techniques or short breaks during stressful periods."
#             )

#         elif "snacks" in msg or "evening snacks" in msg:
#             return (
#                 "Healthy snacks for diabetes include nuts, sprouts, yogurt, or roasted chickpeas. "
#                 "Avoid chips, sweets, and sugary drinks."
#             )

#         elif "medication" in msg or "tablet" in msg:
#             return (
#                 "Take diabetes medications at the same time daily as prescribed. "
#                 "Do not stop them suddenly without consulting your doctor."
#             )


#         # 🧠 Fallback to AI model for other queries
#         if self.generator:
#             try:
#                 prompt = (
#                     f"Health advice: {message}\n"
#                     "Provide a short, simple, factual response focused on health and wellness."
#                 )
#                 response = self.generator(prompt, max_length=70, num_return_sequences=1)[0]["generated_text"]
#                 return response.split("Health advice:")[-1].strip()
#             except Exception:
#                 return "⚠️ Sorry, I couldn’t process that right now. Try again later."
#         else:
#             return "⚠️ AI module is unavailable. Try again later."
