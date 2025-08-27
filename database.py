# Comprehensive Health Database for SehatSaathi Chatbot

# Diseases with detailed information
diseases = {
    "fever": {
        "name": "Fever",
        "symptoms": ["fever", "chills", "body pain", "headache", "fatigue", "sweating"],
        "prevention": "Rest, drink plenty of fluids, take acetaminophen or ibuprofen. Seek medical help if fever is above 103°F (39.4°C) or lasts more than 3 days.",
        "vaccine": None,
        "severity": "mild_to_moderate"
    },
    "dengue": {
        "name": "Dengue Fever",
        "symptoms": ["fever", "headache", "joint pain", "rash", "nausea", "vomiting", "bleeding gums", "severe abdominal pain"],
        "prevention": "Use mosquito nets, wear full clothing, avoid stagnant water, use repellents. No specific treatment - rest and fluids.",
        "vaccine": "Dengue Vaccine (available in some countries)",
        "severity": "moderate_to_severe"
    },
    "malaria": {
        "name": "Malaria",
        "symptoms": ["fever", "chills", "headache", "muscle pain", "fatigue", "nausea", "vomiting", "sweating"],
        "prevention": "Sleep under treated mosquito nets, wear long-sleeved clothes, use repellents, take antimalarial medication if traveling to endemic areas.",
        "vaccine": "RTS,S/AS01 (Mosquirix) - available in some African countries",
        "severity": "moderate_to_severe"
    },
    "covid19": {
        "name": "COVID-19",
        "symptoms": ["fever", "cough", "fatigue", "loss of taste or smell", "sore throat", "headache", "body aches", "shortness of breath"],
        "prevention": "Get vaccinated, wear masks in crowded places, maintain social distance, wash hands frequently, avoid touching face.",
        "vaccine": "Multiple vaccines available (Pfizer, Moderna, AstraZeneca, etc.)",
        "severity": "mild_to_severe"
    },
    "diabetes": {
        "name": "Diabetes",
        "symptoms": ["frequent urination", "excessive thirst", "increased hunger", "weight loss", "fatigue", "blurred vision", "slow healing wounds"],
        "prevention": "Maintain healthy weight, exercise regularly, eat balanced diet, avoid sugary foods, regular check-ups.",
        "vaccine": None,
        "severity": "chronic"
    },
    "hypertension": {
        "name": "High Blood Pressure",
        "symptoms": ["headache", "shortness of breath", "nosebleeds", "chest pain", "dizziness", "vision problems"],
        "prevention": "Reduce salt intake, exercise regularly, maintain healthy weight, limit alcohol, quit smoking, manage stress.",
        "vaccine": None,
        "severity": "chronic"
    },
    "asthma": {
        "name": "Asthma",
        "symptoms": ["wheezing", "shortness of breath", "chest tightness", "coughing", "rapid breathing"],
        "prevention": "Avoid triggers (dust, smoke, pollen), use prescribed inhalers, maintain clean environment, regular check-ups.",
        "vaccine": None,
        "severity": "chronic"
    },
    "tuberculosis": {
        "name": "Tuberculosis (TB)",
        "symptoms": ["persistent cough", "coughing up blood", "chest pain", "weight loss", "fatigue", "night sweats", "fever"],
        "prevention": "Get BCG vaccine, avoid close contact with TB patients, maintain good ventilation, regular health check-ups.",
        "vaccine": "BCG (Bacille Calmette-Guérin)",
        "severity": "moderate_to_severe"
    },
    "hepatitis": {
        "name": "Hepatitis",
        "symptoms": ["jaundice", "abdominal pain", "nausea", "vomiting", "fatigue", "dark urine", "loss of appetite"],
        "prevention": "Get vaccinated for Hepatitis A and B, practice safe sex, avoid sharing needles, maintain hygiene.",
        "vaccine": "Hepatitis A and B vaccines available",
        "severity": "moderate_to_severe"
    },
    "typhoid": {
        "name": "Typhoid Fever",
        "symptoms": ["fever", "headache", "abdominal pain", "diarrhea", "constipation", "rash", "weakness"],
        "prevention": "Get vaccinated, drink clean water, eat cooked food, maintain hygiene, avoid street food.",
        "vaccine": "Typhoid vaccine available",
        "severity": "moderate_to_severe"
    },
    "cholera": {
        "name": "Cholera",
        "symptoms": ["severe diarrhea", "vomiting", "dehydration", "muscle cramps", "rapid heart rate"],
        "prevention": "Drink clean water, eat cooked food, maintain hygiene, get vaccinated if traveling to endemic areas.",
        "vaccine": "Oral cholera vaccine available",
        "severity": "severe"
    },
    "measles": {
        "name": "Measles",
        "symptoms": ["fever", "cough", "runny nose", "red eyes", "rash", "white spots in mouth"],
        "prevention": "Get MMR vaccine, avoid contact with infected persons, maintain hygiene.",
        "vaccine": "MMR (Measles, Mumps, Rubella) vaccine",
        "severity": "moderate"
    },
    "polio": {
        "name": "Polio",
        "symptoms": ["fever", "fatigue", "headache", "vomiting", "stiffness in neck", "pain in limbs", "paralysis"],
        "prevention": "Get polio vaccine (OPV/IPV), maintain hygiene, avoid contaminated water.",
        "vaccine": "OPV (Oral Polio Vaccine) and IPV (Inactivated Polio Vaccine)",
        "severity": "moderate_to_severe"
    },
    "influenza": {
        "name": "Influenza (Flu)",
        "symptoms": ["fever", "cough", "sore throat", "body aches", "fatigue", "headache", "runny nose"],
        "prevention": "Get annual flu vaccine, wash hands frequently, avoid close contact with sick people, maintain hygiene.",
        "vaccine": "Annual influenza vaccine",
        "severity": "mild_to_moderate"
    },
    "pneumonia": {
        "name": "Pneumonia",
        "symptoms": ["cough with phlegm", "fever", "difficulty breathing", "chest pain", "fatigue", "loss of appetite"],
        "prevention": "Get pneumococcal vaccine, quit smoking, maintain hygiene, treat underlying conditions.",
        "vaccine": "Pneumococcal vaccine",
        "severity": "moderate_to_severe"
    },
    "diarrhea": {
        "name": "Acute Diarrhea",
        "symptoms": ["loose watery stools", "abdominal cramps", "nausea", "vomiting", "fever", "dehydration"],
        "prevention": "Drink clean water, eat cooked food, maintain hygiene, wash hands before eating.",
        "vaccine": None,
        "severity": "mild_to_moderate"
    },
    "skin_infection": {
        "name": "Skin Infections",
        "symptoms": ["redness", "swelling", "pain", "itching", "pus", "fever"],
        "prevention": "Keep wounds clean, maintain hygiene, avoid sharing personal items, treat cuts properly.",
        "vaccine": None,
        "severity": "mild_to_moderate"
    },
    "eye_infection": {
        "name": "Eye Infections",
        "symptoms": ["redness", "itching", "discharge", "pain", "blurred vision", "sensitivity to light"],
        "prevention": "Wash hands before touching eyes, avoid sharing eye makeup, maintain contact lens hygiene.",
        "vaccine": None,
        "severity": "mild_to_moderate"
    },
    "ear_infection": {
        "name": "Ear Infections",
        "symptoms": ["ear pain", "hearing loss", "fever", "drainage from ear", "dizziness"],
        "prevention": "Keep ears dry, avoid inserting objects in ears, treat colds promptly.",
        "vaccine": None,
        "severity": "mild_to_moderate"
    },
    "urinary_tract_infection": {
        "name": "Urinary Tract Infection (UTI)",
        "symptoms": ["frequent urination", "burning sensation", "cloudy urine", "strong odor", "pelvic pain"],
        "prevention": "Drink plenty of water, maintain hygiene, urinate after sex, avoid holding urine.",
        "vaccine": None,
        "severity": "mild_to_moderate"
    },
    "food_poisoning": {
        "name": "Food Poisoning",
        "symptoms": ["nausea", "vomiting", "diarrhea", "abdominal cramps", "fever", "dehydration"],
        "prevention": "Cook food thoroughly, maintain hygiene, refrigerate food properly, avoid expired food.",
        "vaccine": None,
        "severity": "mild_to_moderate"
    }
}

# Vaccines with detailed information
vaccines = {
    "Dengue Vaccine": {
        "disease": "Dengue",
        "schedule": "2 doses, 6 months apart",
        "age_group": "9-45 years",
        "effectiveness": "60-80%",
        "side_effects": "Mild fever, headache, muscle pain"
    },
    "MMR Vaccine": {
        "disease": "Measles, Mumps, Rubella",
        "schedule": "2 doses: 12-15 months and 4-6 years",
        "age_group": "Children and adults",
        "effectiveness": "97% for measles",
        "side_effects": "Mild fever, rash, joint pain"
    },
    "Polio Vaccine": {
        "disease": "Polio",
        "schedule": "4 doses: 2, 4, 6-18 months, 4-6 years",
        "age_group": "Children under 6 years",
        "effectiveness": "99%",
        "side_effects": "Mild fever, soreness at injection site"
    },
    "COVID-19 Vaccine": {
        "disease": "COVID-19",
        "schedule": "2 doses, 3-4 weeks apart + booster",
        "age_group": "6 months and older",
        "effectiveness": "90-95%",
        "side_effects": "Fever, fatigue, muscle pain, injection site pain"
    },
    "Hepatitis B Vaccine": {
        "disease": "Hepatitis B",
        "schedule": "3 doses: 0, 1, 6 months",
        "age_group": "All ages",
        "effectiveness": "95%",
        "side_effects": "Mild fever, soreness at injection site"
    },
    "Tetanus Vaccine": {
        "disease": "Tetanus",
        "schedule": "5 doses in childhood + booster every 10 years",
        "age_group": "All ages",
        "effectiveness": "95%",
        "side_effects": "Mild fever, soreness at injection site"
    },
    "Influenza Vaccine": {
        "disease": "Influenza",
        "schedule": "Annual vaccination",
        "age_group": "6 months and older",
        "effectiveness": "40-60%",
        "side_effects": "Mild fever, soreness at injection site"
    },
    "Pneumococcal Vaccine": {
        "disease": "Pneumonia",
        "schedule": "2 doses for children, 1-2 doses for adults",
        "age_group": "Children and adults over 65",
        "effectiveness": "60-70%",
        "side_effects": "Mild fever, soreness at injection site"
    }
}

# Hospitals with detailed information
hospitals = [
    {"name": "City General Hospital", "location": "Bhimtal", "specialization": "General", "contact": "+91-1234567890", "rating": 4.2},
    {"name": "Community Health Center", "location": "Bhimtal", "specialization": "Vaccination", "contact": "+91-1234567891", "rating": 4.0},
    {"name": "District Hospital", "location": "Nainital", "specialization": "Multi-specialty", "contact": "+91-1234567892", "rating": 4.5},
    {"name": "Primary Health Center", "location": "Haldwani", "specialization": "General", "contact": "+91-1234567893", "rating": 3.8},
    {"name": "Medical College Hospital", "location": "Dehradun", "specialization": "Tertiary Care", "contact": "+91-1234567894", "rating": 4.7},
    {"name": "Private Clinic", "location": "Bhimtal", "specialization": "General Practice", "contact": "+91-1234567895", "rating": 4.1},
    {"name": "Emergency Care Center", "location": "Nainital", "specialization": "Emergency", "contact": "+91-1234567896", "rating": 4.3},
    {"name": "Women and Child Hospital", "location": "Haldwani", "specialization": "Obstetrics & Gynecology", "contact": "+91-1234567897", "rating": 4.4}
]

# Doctors with detailed information
doctors = [
    {"name": "Dr. Sharma", "hospital": "City General Hospital", "specialization": "General Medicine", "experience": "15 years", "rating": 4.5},
    {"name": "Dr. Singh", "hospital": "Community Health Center", "specialization": "Pediatrics", "experience": "12 years", "rating": 4.3},
    {"name": "Dr. Patel", "hospital": "District Hospital", "specialization": "Cardiology", "experience": "20 years", "rating": 4.7},
    {"name": "Dr. Gupta", "hospital": "Primary Health Center", "specialization": "General Surgery", "experience": "18 years", "rating": 4.4},
    {"name": "Dr. Verma", "hospital": "Medical College Hospital", "specialization": "Neurology", "experience": "25 years", "rating": 4.8},
    {"name": "Dr. Kumar", "hospital": "Private Clinic", "specialization": "Dermatology", "experience": "10 years", "rating": 4.2},
    {"name": "Dr. Reddy", "hospital": "Emergency Care Center", "specialization": "Emergency Medicine", "experience": "8 years", "rating": 4.6},
    {"name": "Dr. Joshi", "hospital": "Women and Child Hospital", "specialization": "Obstetrics & Gynecology", "experience": "16 years", "rating": 4.5}
]

# Outbreaks with detailed information
outbreaks = [
    {"disease": "Dengue", "location": "Bhimtal", "cases": 15, "date": "2025-08-26", "status": "Active", "severity": "Moderate"},
    {"disease": "Chikungunya", "location": "Bhimtal", "cases": 5, "date": "2025-08-25", "status": "Active", "severity": "Low"},
    {"disease": "COVID-19", "location": "Nainital", "cases": 8, "date": "2025-08-24", "status": "Active", "severity": "Low"},
    {"disease": "Typhoid", "location": "Haldwani", "cases": 12, "date": "2025-08-23", "status": "Active", "severity": "Moderate"},
    {"disease": "Cholera", "location": "Dehradun", "cases": 3, "date": "2025-08-22", "status": "Contained", "severity": "Low"}
]

# Common symptoms and their possible causes
symptoms_database = {
    "fever": ["viral infection", "bacterial infection", "dengue", "malaria", "typhoid", "covid19", "influenza"],
    "headache": ["tension", "migraine", "sinus infection", "dehydration", "stress", "eye strain"],
    "cough": ["common cold", "influenza", "covid19", "asthma", "bronchitis", "pneumonia"],
    "fatigue": ["lack of sleep", "stress", "anemia", "diabetes", "thyroid problems", "depression"],
    "nausea": ["food poisoning", "gastroenteritis", "migraine", "pregnancy", "motion sickness"],
    "diarrhea": ["food poisoning", "viral infection", "bacterial infection", "parasites", "medication side effects"],
    "abdominal_pain": ["gastritis", "ulcer", "appendicitis", "gallstones", "food poisoning", "menstrual cramps"],
    "chest_pain": ["heartburn", "anxiety", "muscle strain", "heart problems", "lung problems"],
    "shortness_of_breath": ["asthma", "anxiety", "heart problems", "lung problems", "anemia"],
    "joint_pain": ["arthritis", "injury", "overuse", "infection", "autoimmune disease"],
    "rash": ["allergic reaction", "viral infection", "bacterial infection", "fungal infection", "heat rash"],
    "itching": ["allergic reaction", "dry skin", "fungal infection", "parasites", "liver problems"]
}

# Emergency symptoms that require immediate attention
emergency_symptoms = [
    "severe chest pain",
    "difficulty breathing",
    "severe bleeding",
    "unconsciousness",
    "severe head injury",
    "paralysis",
    "severe abdominal pain",
    "high fever with rash",
    "seizures",
    "sudden vision loss"
]

# Functions
def find_disease_by_symptom(user_symptoms):
    """Find diseases based on user symptoms"""
    matched = []
    for disease_key, info in diseases.items():
        for symptom in user_symptoms:
            if symptom.lower() in [s.lower() for s in info["symptoms"]]:
                matched.append(info["name"])
    return list(set(matched))

def find_hospital_by_location(location):
    """Find hospitals in a specific location"""
    return [h for h in hospitals if location.lower() in h["location"].lower()]

def find_doctor_by_hospital(hospital_name):
    """Find doctors in a specific hospital"""
    return [d for d in doctors if hospital_name.lower() in d["hospital"].lower()]

def find_outbreaks_by_location(location):
    """Find outbreaks in a specific location"""
    return [o for o in outbreaks if location.lower() in o["location"].lower()]

def get_vaccine_info(disease_name):
    """Get vaccine information for a specific disease"""
    for vaccine_name, info in vaccines.items():
        if disease_name.lower() in info["disease"].lower():
            return info
    return None

def get_emergency_advice(symptom):
    """Get emergency advice for severe symptoms"""
    if any(emergency in symptom.lower() for emergency in emergency_symptoms):
        return "This is a medical emergency! Please call emergency services immediately or go to the nearest hospital."
    return None

def get_general_health_tips():
    """Get general health and wellness tips"""
    return [
        "Drink 8-10 glasses of water daily",
        "Exercise for at least 30 minutes daily",
        "Eat a balanced diet with fruits and vegetables",
        "Get 7-9 hours of sleep daily",
        "Wash hands frequently with soap and water",
        "Avoid smoking and excessive alcohol",
        "Maintain a healthy weight",
        "Get regular health check-ups",
        "Practice stress management techniques",
        "Keep vaccinations up to date"
    ]

def get_first_aid_tips():
    """Get basic first aid information"""
    return {
        "cuts_and_wounds": "Clean with soap and water, apply antiseptic, cover with sterile bandage",
        "burns": "Cool with running water for 10-15 minutes, don't apply ice or butter",
        "fever": "Rest, drink fluids, take acetaminophen, seek medical help if above 103°F",
        "headache": "Rest in a quiet, dark room, drink water, take pain relievers",
        "nausea": "Rest, drink clear fluids, avoid solid foods, seek help if severe"
    }
