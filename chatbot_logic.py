from database import (
    find_disease_by_symptom, find_hospital_by_location, find_doctor_by_hospital, 
    find_outbreaks_by_location, get_vaccine_info, get_emergency_advice, 
    get_general_health_tips, get_first_aid_tips, symptoms_database, diseases, vaccines
)

def get_bot_response(user_text, user_location=None):
    user_text_lower = user_text.lower()
    response = ""

    # Check for emergency symptoms first
    emergency_advice = get_emergency_advice(user_text)
    if emergency_advice:
        return "🚨 EMERGENCY: " + emergency_advice

    # Extract symptoms from user input
    all_symptoms = []
    for symptom in symptoms_database.keys():
        if symptom in user_text_lower:
            all_symptoms.append(symptom)
    
    # Also check for common symptom variations
    symptom_variations = {
        "fever": ["fever", "high temperature", "hot", "burning"],
        "headache": ["headache", "head pain", "migraine", "head ache"],
        "cough": ["cough", "coughing", "dry cough", "wet cough"],
        "fatigue": ["fatigue", "tired", "exhausted", "weak", "lethargic"],
        "nausea": ["nausea", "nauseous", "sick", "queasy"],
        "diarrhea": ["diarrhea", "loose stools", "watery stools", "stomach upset"],
        "abdominal_pain": ["stomach pain", "abdominal pain", "belly pain", "tummy ache"],
        "chest_pain": ["chest pain", "chest discomfort", "heart pain"],
        "shortness_of_breath": ["shortness of breath", "difficulty breathing", "breathless", "can't breathe"],
        "joint_pain": ["joint pain", "arthritis", "bone pain", "muscle pain"],
        "rash": ["rash", "skin rash", "red spots", "skin irritation"],
        "itching": ["itching", "itchy", "pruritus"]
    }
    
    for symptom, variations in symptom_variations.items():
        if any(var in user_text_lower for var in variations):
            all_symptoms.append(symptom)

    # Symptom-based response
    if all_symptoms:
        diseases_found = find_disease_by_symptom(all_symptoms)
        if diseases_found:
            response += f"Based on your symptoms ({', '.join(all_symptoms)}), possible conditions: {', '.join(diseases_found)}.\n\n"
            
            for disease_name in diseases_found:
                # Find disease details
                for disease_key, disease_info in diseases.items():
                    if disease_info["name"] == disease_name:
                        response += f"📋 {disease_name}:\n"
                        response += f"   • Symptoms: {', '.join(disease_info['symptoms'])}\n"
                        response += f"   • Prevention: {disease_info['prevention']}\n"
                        if disease_info['vaccine']:
                            response += f"   • Vaccine: {disease_info['vaccine']}\n"
                        response += f"   • Severity: {disease_info['severity']}\n\n"
                        break
        else:
            response += f"I can see you're experiencing {', '.join(all_symptoms)}. While these symptoms can have various causes, here are some general tips:\n"
            response += "• Rest and stay hydrated\n"
            response += "• Monitor your symptoms\n"
            response += "• Seek medical attention if symptoms worsen or persist\n\n"

    # Disease-specific queries
    for disease_key, disease_info in diseases.items():
        if disease_key in user_text_lower or disease_info["name"].lower() in user_text_lower:
            response += f"📋 {disease_info['name']} Information:\n"
            response += f"   • Symptoms: {', '.join(disease_info['symptoms'])}\n"
            response += f"   • Prevention: {disease_info['prevention']}\n"
            if disease_info['vaccine']:
                response += f"   • Vaccine: {disease_info['vaccine']}\n"
            response += f"   • Severity: {disease_info['severity']}\n\n"

    # Vaccine queries
    if any(word in user_text_lower for word in ["vaccine", "vaccination", "immunization", "shot", "injection"]):
        response += "💉 Vaccine Information:\n"
        for vaccine_name, vaccine_info in vaccines.items():
            if vaccine_name.lower() in user_text_lower or vaccine_info["disease"].lower() in user_text_lower:
                response += f"   • {vaccine_name}:\n"
                response += f"     - Disease: {vaccine_info['disease']}\n"
                response += f"     - Schedule: {vaccine_info['schedule']}\n"
                response += f"     - Age Group: {vaccine_info['age_group']}\n"
                response += f"     - Effectiveness: {vaccine_info['effectiveness']}\n"
                response += f"     - Side Effects: {vaccine_info['side_effects']}\n\n"
        
        if "vaccine" in user_text_lower and not any(v["disease"].lower() in user_text_lower for v in vaccines.values()):
            response += "Common vaccines include: MMR, Polio, COVID-19, Hepatitis B, Tetanus, Influenza, and Pneumococcal vaccines.\n\n"

    # Prevention queries
    if any(word in user_text_lower for word in ["prevent", "prevention", "avoid", "protect"]):
        response += "🛡️ General Prevention Tips:\n"
        health_tips = get_general_health_tips()
        for tip in health_tips[:5]:  # Show first 5 tips
            response += f"   • {tip}\n"
        response += "\n"

    # First aid queries
    if any(word in user_text_lower for word in ["first aid", "emergency", "injury", "wound", "burn", "cut"]):
        response += "🚑 First Aid Information:\n"
        first_aid_tips = get_first_aid_tips()
        for category, advice in first_aid_tips.items():
            if category.replace("_", " ") in user_text_lower:
                response += f"   • {category.replace('_', ' ').title()}: {advice}\n"
        response += "\n"

    # Hospital and doctor queries
    if user_location:
        nearby_hospitals = find_hospital_by_location(user_location)
        if nearby_hospitals:
            response += f"🏥 Hospitals near {user_location}:\n"
            for hospital in nearby_hospitals:
                response += f"   • {hospital['name']} ({hospital['specialization']})\n"
                response += f"     Contact: {hospital['contact']}, Rating: {hospital['rating']}/5\n"
                
                # Find doctors in this hospital
                doctors_list = find_doctor_by_hospital(hospital['name'])
                if doctors_list:
                    response += f"     Doctors:\n"
                    for doc in doctors_list:
                        response += f"       - {doc['name']} ({doc['specialization']}, {doc['experience']}, Rating: {doc['rating']}/5)\n"
                response += "\n"
        else:
            response += f"No hospitals found near {user_location}. Consider checking nearby cities.\n\n"

        # Outbreak alerts
        outbreak_list = find_outbreaks_by_location(user_location)
        if outbreak_list:
            response += "⚠️ Recent outbreak alerts in your area:\n"
            for outbreak in outbreak_list:
                response += f"   • {outbreak['disease']}: {outbreak['cases']} cases on {outbreak['date']}\n"
                response += f"     Status: {outbreak['status']}, Severity: {outbreak['severity']}\n"
            response += "\n"

    # General health queries
    if any(word in user_text_lower for word in ["health", "wellness", "fitness", "diet", "exercise"]):
        response += "💪 General Health & Wellness:\n"
        health_tips = get_general_health_tips()
        for tip in health_tips:
            response += f"   • {tip}\n"
        response += "\n"

    # Medication queries
    if any(word in user_text_lower for word in ["medicine", "medication", "drug", "pill", "tablet"]):
        response += "💊 Medication Information:\n"
        response += "   • Always consult a doctor before taking any medication\n"
        response += "   • Follow prescribed dosages and schedules\n"
        response += "   • Be aware of potential side effects\n"
        response += "   • Store medications properly\n"
        response += "   • Don't share medications with others\n\n"

    # Mental health queries
    if any(word in user_text_lower for word in ["stress", "anxiety", "depression", "mental", "mood"]):
        response += "🧠 Mental Health Support:\n"
        response += "   • Practice stress management techniques (meditation, deep breathing)\n"
        response += "   • Maintain regular sleep schedule\n"
        response += "   • Stay connected with friends and family\n"
        response += "   • Consider professional counseling if needed\n"
        response += "   • Exercise regularly to boost mood\n\n"

    # Pregnancy and child health
    if any(word in user_text_lower for word in ["pregnancy", "pregnant", "baby", "child", "infant"]):
        response += "🤱 Pregnancy & Child Health:\n"
        response += "   • Regular prenatal check-ups are essential\n"
        response += "   • Maintain healthy diet and avoid harmful substances\n"
        response += "   • Get recommended vaccinations during pregnancy\n"
        response += "   • Follow child vaccination schedule\n"
        response += "   • Consult pediatrician for child health concerns\n\n"

    # Fallback response
    if response.strip() == "":
        response = "I'm here to help with health-related questions! You can ask me about:\n"
        response += "   • Symptoms and possible conditions\n"
        response += "   • Disease information and prevention\n"
        response += "   • Vaccination schedules\n"
        response += "   • Hospital and doctor recommendations\n"
        response += "   • First aid and emergency care\n"
        response += "   • General health and wellness tips\n\n"
        response += "Try asking about specific symptoms, diseases, or health topics!"

    return response.strip()
